r"""Асинхронный сервер для сбора и хранения метрик.

Этот модуль реализует TCP-сервер для приема метрик времени выполнения
по текстовому протоколу. Сервер поддерживает конкурентные подключения
и сохраняет все метрики в памяти.

Протокол:
    PUT <metric> <value> <timestamp> - сохранить метрику
    GET <metric> - получить метрику (используйте * для получения всех)

Формат ответов:
    ok\n<data>\n\n - успешный ответ
    error\n<message>\n\n - ошибка

Пример использования:
    Запуск сервера:
        $ python server.py

    Подключение через telnet:
        $ telnet 127.0.0.1 8000
        put cpu.load 75.5 1734567890
        ok

        get cpu.load
        ok
        cpu.load 75.5 1734567890

        get *
        ok
        cpu.load 75.5 1734567890

    Подключение через клиент:
        >>> from client import Client
        >>> client = Client('127.0.0.1', 8000)
        >>> client.put('cpu.load', 75.5)
        >>> data = client.get('*')

Note:
    В этой документации символы \n используются для наглядности.
    В реальном протоколе это управляющие символы перевода строки.

Требования:
    Python 3.7+ (использует asyncio)
"""

import asyncio
from asyncio import Protocol
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import Dict, List, Tuple

# Глобальное хранилище метрик
# Структура: {metric_name: [(timestamp, value), ...]}
data_storage: "Dict[str, List[Tuple[int, float]]]" = {}


class ClientServerProtocol(Protocol):
    r"""Протокол обработки команд для сервера метрик.

    Реализует текстовый протокол взаимодействия с клиентами.
    Каждое подключение получает свой экземпляр протокола.

    Формат команд:
        put <metric_name> <value> <timestamp>
        get <metric_name>
        get *

    Формат ответов:
        ok\n<data>\n\n - успешный ответ
        error\n<message>\n\n - ошибка

    Attributes:
        transport: asyncio транспорт для отправки ответов клиенту

    Example:
        >>> protocol = ClientServerProtocol()
        >>> # В реальности методы вызываются asyncio автоматически
    """

    def connection_made(self, transport):
        """Сохраняет транспорт при установке соединения.

        Вызывается автоматически при подключении клиента.
        Сохраняет транспорт для последующей отправки ответов.

        Args:
            transport: asyncio транспорт, связанный с соединением
        """
        self.transport = transport

    def data_received(self, data):
        r"""Обрабатывает полученные от клиента данные.

        Парсит команду, выполняет соответствующее действие и отправляет ответ.
        Поддерживает команды get и put в текстовом формате.

        Args:
            data (bytes): Полученные данные в байтовом формате.
                Ожидается формат: "команда аргументы\n"
                Примеры:
                - b"get cpu.load\n"
                - b"put memory.used 2048.5 1734567890\n"

        Returns:
            None: Ответ отправляется через self.transport.write()

        Raises:
            ValueError: При некорректном формате числа (обрабатывается внутри)

        Note:
            - Команда 'put *' запрещена - сервер вернет ошибку
            - Метрики хранятся в глобальном словаре data_storage
            - Каждая метрика хранит список кортежей (timestamp, value), отсортированный по timestamp
            - Дубликаты (одинаковый timestamp и value) игнорируются

        Примеры:
            Клиент: "get cpu.load\n"
            Ответ: "ok\ncpu.load 75.5 1734567890\n\n"

            Клиент: "put cpu.load 80.0 1734567900\n"
            Ответ: "ok\n\n"

            Клиент: "put * 123 456\n"
            Ответ: "error\nkey cannot contain *\n\n"
        """
        result: "str" = "error\nwrong command\n\n"
        command: "str" = data.decode("utf-8").strip("\r\n")

        piece_msg: "List[str]" = command.split(" ")

        if piece_msg[0] == "get":
            result = "ok\n"

            if piece_msg[1] == "*":
                for key, values in data_storage.items():
                    for value in values:
                        result += f"{key} {value[1]} {value[0]}\n"

            else:
                if piece_msg[1] in data_storage:
                    for value in data_storage[piece_msg[1]]:
                        result += f"{piece_msg[1]} {value[1]} {value[0]}\n"

            result += "\n"

        elif piece_msg[0] == "put":
            if piece_msg[1] == "*":
                result = "error\nkey cannot contain *\n\n"

            else:
                if not piece_msg[1] in data_storage:
                    data_storage[piece_msg[1]] = []

                try:
                    timestamp: "int" = int(piece_msg[3])
                    value: "float" = float(piece_msg[2])

                    if not (timestamp, value) in data_storage[piece_msg[1]]:
                        data_storage[piece_msg[1]].append((timestamp, value))
                        data_storage[piece_msg[1]].sort(key=lambda item: item[0])

                    result = "ok\n\n"

                except ValueError:
                    result = "error\nvalue error\n\n"

        self.transport.write(result.encode("utf-8"))

    def connection_lost(self, exc):
        """Вызывается при потере соединения с клиентом.

        Args:
            exc: Исключение, если соединение было разорвано из-за ошибки,
                иначе None при нормальном закрытии.
        """
        if exc:
            print(f"Соединение потеряно из-за ошибки: {exc}")
        else:
            print("Клиент отключился")


def run_server(host: str, port: int) -> None:
    """Запускает асинхронный сервер метрик.

    Создает событийный цикл, запускает сервер на указанном хосте и порту,
    и начинает обработку входящих подключений. Сервер работает до получения
    сигнала KeyboardInterrupt (Ctrl+C).

    Args:
        host (str): Адрес для прослушивания.
            Обычно '127.0.0.1' (localhost) или '0.0.0.0' (все интерфейсы).
        port (int): Номер порта для прослушивания.
            Обычно 8000 для тестового сервера.

    Returns:
        None: Функция не возвращает значение, сервер работает бесконечно.

    Raises:
        OSError: Если порт уже занят или недоступен.
        KeyboardInterrupt: Обрабатывается внутри для корректного завершения.

    Example:
        >>> # Запуск сервера на localhost:8000
        >>> run_server('127.0.0.1', 8000)

        >>> # Запуск на всех интерфейсах
        >>> run_server('0.0.0.0', 8000)

    Note:
        Функция создает новый событийный цикл asyncio, что делает ее
        совместимой с Python 3.10+ (в отличие от устаревшей get_event_loop()).

    Поведение при завершении:
        1. При нажатии Ctrl+C выводится сообщение "Остановка сервера..."
        2. Сервер закрывает все подключения
        3. Цикл событий корректно завершается
        4. Ресурсы освобождаются

    Предупреждения:
        Функция блокирует выполнение (run_forever).
        Для запуска в фоне используйте asyncio.create_task().
    """
    # Создаем новый событийный цикл (работает в Python 3.10+)
    loop = asyncio.new_event_loop()
    # Устанавливаем его как текущий
    asyncio.set_event_loop(loop)

    # Создаем корутину для запуска сервера
    coro = loop.create_server(ClientServerProtocol, host, port)
    # Запускаем корутину и получаем объект сервера
    server = loop.run_until_complete(coro)

    print(f"Сервер запущен на {host}:{port}")
    print("Нажмите Ctrl+C для остановки")

    try:
        # Запускаем бесконечный цикл обработки событий
        loop.run_forever()
    except KeyboardInterrupt:
        # Обрабатываем прерывание от пользователя
        print("\nОстановка сервера...")
    finally:
        # Корректно завершаем работу сервера
        server.close()
        loop.run_until_complete(server.wait_closed())
        loop.close()
        print("Сервер остановлен")


if __name__ == "__main__":
    # Запуск сервера
    run_server("127.0.0.1", 8000)

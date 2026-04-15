Примеры использования
=====================

Пример 1: Мониторинг системы
----------------------------

.. code-block:: python

    from client import Client
    import time

    client = Client('127.0.0.1', 8000)

    # Сбор и отправка метрик каждые 60 секунд
    while True:
        # Здесь можно получить реальные метрики системы
        cpu = 45.5
        memory = 8192

        client.put('system.cpu', cpu)
        client.put('system.memory', memory)

        time.sleep(60)

Пример 2: Анализ трендов
------------------------

.. code-block:: python

    from client import Client

    client = Client('127.0.0.1', 8000)

    # Получение исторических данных
    data = client.get('cpu.load')

    # Анализ
    values = [v for _, v in data.get('cpu.load', [])]
    if values:
        avg = sum(values) / len(values)
        max_val = max(values)
        min_val = min(values)

        print(f"Среднее: {avg:.2f}")
        print(f"Максимум: {max_val:.2f}")
        print(f"Минимум: {min_val:.2f}")
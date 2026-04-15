Быстрый старт
=============

Запуск сервера
--------------

Откройте терминал и выполните:

.. code-block:: bash

    python server.py

Вы увидите:

.. code-block:: text

    Сервер запущен на 127.0.0.1:8000
    Нажмите Ctrl+C для остановки

Подключение через telnet
------------------------

Откройте второй терминал:

.. code-block:: bash

    telnet 127.0.0.1 8000

Отправка метрики
----------------

.. code-block:: text

    put cpu.load 75.5 1734567890
    ok

Получение метрики
-----------------

.. code-block:: text

    get cpu.load
    ok
    cpu.load 75.5 1734567890

Получение всех метрик
---------------------

.. code-block:: text

    get *
    ok
    cpu.load 75.5 1734567890

Использование Python клиента
----------------------------

.. code-block:: python

    from client import Client

    client = Client('127.0.0.1', 8000)

    # Отправка метрики
    client.put('cpu.load', 75.5)

    # Получение метрики
    data = client.get('cpu.load')
    print(data)

Остановка сервера
-----------------

Нажмите ``Ctrl+C`` в терминале с сервером.
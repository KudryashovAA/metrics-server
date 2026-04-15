Протокол
========

Формат команд
-------------

**PUT** - сохранение метрики:

.. code-block:: text

    put <metric_name> <value> <timestamp>

- ``metric_name`` - имя метрики (не может быть ``*``)
- ``value`` - значение (целое или дробное число)
- ``timestamp`` - временная метка (целое число)

**GET** - получение метрики:

.. code-block:: text

    get <metric_name>

- ``metric_name`` - имя метрики или ``*`` для всех

Формат ответов
--------------

**Успешный ответ**:

.. code-block:: text

    ok\n<data>\n\n

**Ошибка**:

.. code-block:: text

    error\n<message>\n\n

Примеры
-------

.. code-block:: text

    # Отправка метрики
    put cpu.load 75.5 1734567890
    ok

    # Получение метрики
    get cpu.load
    ok
    cpu.load 75.5 1734567890

    # Ошибка: имя метрики не может быть *
    put * 123 456
    error
    key cannot contain *

Коды ошибок
-----------

* ``wrong command`` - неизвестная команда
* ``key cannot contain *`` - попытка использовать ``*`` в put
* ``value error`` - ошибка преобразования числа
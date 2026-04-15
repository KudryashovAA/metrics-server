Модуль server
=============

.. automodule:: server
   :members:
   :undoc-members:
   :show-inheritance:

Глобальная переменная
---------------------

.. data:: data_storage

   Глобальное хранилище метрик.

   **Структура:** ``{metric_name: [(timestamp, value), ...]}``

   **Тип:** ``Dict[str, List[Tuple[int, float]]]``

   Пример содержимого:

   .. code-block:: python

       {
           "cpu.load": [(1734567890, 75.5), (1734567900, 80.0)],
           "memory.used": [(1734567895, 2048.5)]
       }
import unittest
from main import TaskQueue, Task


class TestTaskQueue(unittest.TestCase):

    def setUp(self):
        self.queue = TaskQueue()
        self.queue.add_task(Task("Задача 1", priority=1, status="todo", duration=2))
        self.queue.add_task(Task("Задача 2", priority=3, status="done", duration=3))
        self.queue.add_task(Task("Задача 3", priority=2, status="todo", duration=1))

    def test_iteration_and_list(self):
        """Тест 1: Проверка итератора и конвертации в список (list)"""
        tasks_list = list(self.queue)

        # Проверяем, что в списке ровно 3 задачи
        self.assertEqual(len(tasks_list), 3)
        # Проверяем, что первая задача называется правильно
        self.assertEqual(tasks_list[0].name, "Задача 1")

    def test_sum_function(self):
        """Тест 2: Проверка магического метода сложения (__radd__)"""
        total_time = sum(self.queue)

        # Ожидаем 6 часов, так как 2 + 3 + 1 = 6
        self.assertEqual(total_time, 6)

    def test_generator_status_filter(self):
        """Тест 3: Проверка ленивого фильтра по статусу"""
        # Превращаем результат генератора в список, чтобы проверить
        todo_tasks = list(self.queue.filter_by_status("todo"))

        # Задач со статусом todo должно быть ровно 2
        self.assertEqual(len(todo_tasks), 2)
        # Убеждаемся, что фильтр не захватил выполненную "Задачу 2"
        self.assertEqual(todo_tasks[0].name, "Задача 1")
        self.assertEqual(todo_tasks[1].name, "Задача 3")

    def test_generator_priority_filter(self):
        """Тест 4: Проверка ленивого фильтра по приоритету"""
        # Ищем задачи с приоритетом 2 и выше
        high_priority_tasks = list(self.queue.filter_by_priority(2))
        self.assertEqual(len(high_priority_tasks), 2)


if __name__ == "__main__":
    unittest.main()

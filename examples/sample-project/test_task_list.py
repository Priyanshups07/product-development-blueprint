import unittest
from task_list import TaskList


class Tests(unittest.TestCase):
    def test_add(self):
        tl = TaskList().add("Write docs")
        self.assertEqual(len(tl.tasks), 1)
        self.assertEqual(tl.tasks[0].title, "Write docs")
        self.assertFalse(tl.tasks[0].completed)

    def test_blank(self):
        with self.assertRaises(ValueError):
            TaskList().add("   ")

    def test_complete(self):
        tl = TaskList().add("Write docs").complete(1)
        self.assertTrue(tl.tasks[0].completed)

    def test_immutable(self):
        tl1 = TaskList().add("Task 1")
        tl2 = tl1.add("Task 2")
        tl3 = tl2.complete(1)
        self.assertEqual(len(tl1.tasks), 1)
        self.assertEqual(len(tl2.tasks), 2)
        self.assertFalse(tl2.tasks[0].completed)
        self.assertTrue(tl3.tasks[0].completed)

    def test_invalid(self):
        tl = TaskList().add("Task 1")
        with self.assertRaises(KeyError):
            tl.complete(99)

    def test_negative(self):
        tl = TaskList().add("Task 1")
        with self.assertRaises(ValueError):
            tl.complete(-1)

    def test_remaining(self):
        tl = TaskList().add("Task 1").add("Task 2").complete(1)
        rem = tl.remaining()
        self.assertEqual(len(rem), 1)
        self.assertEqual(rem[0].title, "Task 2")


if __name__ == "__main__":
    unittest.main()

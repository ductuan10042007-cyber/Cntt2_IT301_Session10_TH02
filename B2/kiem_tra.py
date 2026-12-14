
import unittest
import subprocess
import sys

from mau_in import (
    LinkedStack,
    make_templates,
    check_template,
    add_template,
    validate_input
)


class TestLinkedStack(unittest.TestCase):

    def test_stack_operations(self):
        stack = LinkedStack()

        self.assertTrue(stack.is_empty())

        stack.push("A")
        stack.push("B")

        self.assertEqual(stack.size(), 2)
        self.assertEqual(stack.peek(), "B")
        self.assertEqual(stack.pop(), "B")
        self.assertEqual(stack.pop(), "A")
        self.assertTrue(stack.is_empty())

    def test_pop_empty(self):
        stack = LinkedStack()

        self.assertIsNone(stack.pop())
        self.assertIsNone(stack.peek())


class TestCheckTemplate(unittest.TestCase):

    def test_valid_templates(self):
        valid_templates = [
            "{ten_khach}",
            "[ma_don]",
            "(tong_tien)",
            "([{}])",
            '"{" "}"',
            'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
        ]

        for template in valid_templates:
            with self.subTest(template=template):
                result, message = check_template(template)
                self.assertTrue(result)
                self.assertEqual(message, "Hợp lệ")

    def test_invalid_templates(self):
        invalid_templates = [
            "Phí ship)",
            "Tổng: {tong_tien",
            "Giảm (10%]",
            "([)]",
            'abc "hello'
        ]

        for template in invalid_templates:
            with self.subTest(template=template):
                result, message = check_template(template)
                self.assertFalse(result)
                self.assertNotEqual(message, "Hợp lệ")

    def test_edge_case_positions(self):
        test_cases = [
            ("([)]", "Vị trí 3"),
            ("a)(", "Vị trí 2"),
            ("{[(", "Vị trí 3"),
            ("Tổng: {tong_tien", "Vị trí 7"),
            ("Giảm (10%]", "Vị trí 10"),
            ('abc "hello', "Vị trí 5")
        ]

        for template, expected in test_cases:
            with self.subTest(template=template):
                result, message = check_template(template)

                self.assertFalse(result)
                self.assertIn(expected, message)

    def test_first_error(self):
        result, message = check_template("a)(")

        self.assertFalse(result)
        self.assertIn("Vị trí 2", message)


class TestAddTemplate(unittest.TestCase):

    def test_make_templates(self):
        templates = make_templates()

        self.assertEqual(len(templates), 3)

    def test_add_valid_template(self):
        templates = make_templates()

        result, message = add_template(
            templates,
            "{ma_khach_hang}"
        )

        self.assertTrue(result)
        self.assertEqual(len(templates), 4)

    def test_reject_invalid_template(self):
        templates = make_templates()
        old_size = len(templates)

        result, message = add_template(
            templates,
            "Giảm (10%]"
        )

        self.assertFalse(result)
        self.assertEqual(len(templates), old_size)

    def test_reject_empty_template(self):
        templates = make_templates()

        result, message = add_template(templates, "   ")

        self.assertFalse(result)
        self.assertIn("không được để trống", message)

    def test_reject_long_template(self):
        templates = make_templates()

        result, message = add_template(
            templates,
            "A" * 201
        )

        self.assertFalse(result)
        self.assertIn("200 ký tự", message)

    def test_validate_input(self):
        self.assertTrue(validate_input("ABC")[0])
        self.assertFalse(validate_input("")[0])
        self.assertFalse(validate_input("A" * 201)[0])


class TestMainProgram(unittest.TestCase):

    def test_main_menu(self):
        user_input = "\n".join([
            "1",
            "3",
            "2",
            "Tổng: {tong_tien",
            "3",
            "2",
            "Giảm (10%]",
            "3",
            "1",
            "Phí ship)",
            "2",
            "Sai ngoặc )",
            "9",
            "4",
            ""
        ])

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            capture_output=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)

        self.assertIn("Khách: {ten_khach}", output)
        self.assertIn("Vị trí 7", output)
        self.assertIn("Vị trí 10", output)
        self.assertIn("Không hợp lệ", output)
        self.assertIn("Lựa chọn không hợp lệ", output)
        self.assertIn("Mẫu in không hợp lệ", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)

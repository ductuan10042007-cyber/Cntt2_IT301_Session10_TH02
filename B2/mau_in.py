
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def clean(text):
    return text.strip()


class LinkedStack:
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None

        data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return data

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size


def make_templates():
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]


def check_template(template):
    """
    Kiểm tra tính hợp lệ của mẫu in.

    Trả về:
        (True, "Hợp lệ") nếu mẫu đúng.

        (False, thông_báo_lỗi) nếu mẫu sai.

    Các lỗi:
        1. Dấu đóng không có dấu mở.
        2. Dấu đóng không khớp với dấu mở.
        3. Nháy kép chưa đóng.
        4. Dấu mở chưa được đóng.

    Vị trí được tính từ 1.
    """

    bracket_pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    opening_brackets = ('(', '[', '{')

    stack = LinkedStack()

    in_string = False
    quote_position = None

    for index, char in enumerate(template):
        position = index + 1

        # Xử lý dấu nháy kép
        if char == '"':
            if not in_string:
                in_string = True
                quote_position = position
            else:
                in_string = False
                quote_position = None

            continue

        # Bỏ qua toàn bộ nội dung trong nháy kép
        if in_string:
            continue

        # Gặp ngoặc mở thì đưa vào ngăn xếp
        if char in opening_brackets:
            stack.push((char, position))

        # Gặp ngoặc đóng thì kiểm tra
        elif char in bracket_pairs:
            if stack.is_empty():
                return (
                    False,
                    f"Vị trí {position}: dấu '{char}' không có dấu mở tương ứng"
                )

            opening_char, opening_position = stack.pop()

            if opening_char != bracket_pairs[char]:
                return (
                    False,
                    f"Vị trí {position}: dấu '{char}' không khớp "
                    f"với '{opening_char}' ở vị trí {opening_position}"
                )

    # Kiểm tra nháy kép chưa đóng
    if in_string:
        return (
            False,
            f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"
        )

    # Kiểm tra ngoặc mở chưa đóng
    if not stack.is_empty():
        opening_char, opening_position = stack.peek()

        return (
            False,
            f"Vị trí {opening_position}: dấu '{opening_char}' chưa được đóng"
        )

    return True, "Hợp lệ"


def add_template(templates, template):
    """
    Thêm mẫu in nếu hợp lệ.

    Không thêm nếu mẫu rỗng, dài hơn 200 ký tự
    hoặc có lỗi ngoặc.
    """

    template = clean(template)

    if not template:
        return False, "Mẫu in không được để trống"

    if len(template) > 200:
        return False, "Mẫu in không được dài hơn 200 ký tự"

    is_valid, message = check_template(template)

    if not is_valid:
        return False, message

    templates.append(template)

    return True, "Thêm mẫu in thành công"


def validate_input(template):
    """
    Kiểm tra dữ liệu đầu vào.
    """

    template = clean(template)

    if not template:
        return False, "Mẫu in không được để trống"

    if len(template) > 200:
        return False, "Mẫu in không được dài hơn 200 ký tự"

    return True, "Dữ liệu hợp lệ"

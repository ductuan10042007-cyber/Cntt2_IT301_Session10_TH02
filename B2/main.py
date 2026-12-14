
from mau_in import (
    make_templates,
    clean,
    check_template,
    add_template,
    validate_input
)


def show_templates(templates):
    print("\n===== DANH SÁCH MẪU IN =====")

    if not templates:
        print("Chưa có mẫu in nào")
        return

    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def add_new_template(templates):
    print("\n===== THÊM MẪU IN =====")

    template = input("Nhập mẫu in: ")
    template = clean(template)

    success, message = add_template(templates, template)

    print(message)


def check_one_template():
    print("\n1. Chỉ báo đúng/sai  2. Chi tiết lỗi")

    choice = input("Chọn cách kiểm tra: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ")
        return

    template = input("Mẫu in: ")
    template = clean(template)

    is_valid, message = validate_input(template)

    if not is_valid:
        print(message)
        return

    is_valid, error_message = check_template(template)

    if choice == "1":
        if is_valid:
            print("Hợp lệ")
        else:
            print("Không hợp lệ")

    else:
        if is_valid:
            print("Hợp lệ")
        else:
            print(error_message)


def main():
    templates = make_templates()

    while True:
        print("\n===== SAPO - MẪU IN HÓA ĐƠN =====")
        print("1. Xem các mẫu in")
        print("2. Thêm mẫu in")
        print("3. Kiểm tra một mẫu")
        print("4. Thoát")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_templates(templates)

        elif choice == "2":
            add_new_template(templates)

        elif choice == "3":
            check_one_template()

        elif choice == "4":
            print("Đã thoát chương trình")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()

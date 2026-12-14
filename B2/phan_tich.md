
# PHÂN TÍCH - SAPO PRINT TEMPLATE CLI

## 1. Mục tiêu

Xây dựng chương trình quản lý mẫu in hóa đơn Sapo.

Sử dụng LinkedStack để kiểm tra thứ tự đóng mở của ba loại ngoặc:

- ()
- []
- {}

Ngoài ra, chương trình bỏ qua các ký tự ngoặc nằm trong nháy kép.

Chương trình phải xác định lỗi đầu tiên và vị trí xuất hiện lỗi.

## 2. Phân tích Input / Output

### Chức năng 1: Xem các mẫu in

Input:
- Người dùng chọn chức năng 1.

Output:
- Hiển thị toàn bộ mẫu in trong danh sách.
- Mỗi mẫu có số thứ tự.

Trường hợp đặc biệt:
- Nếu danh sách rỗng, thông báo chưa có mẫu in.

### Chức năng 2: Thêm mẫu in

Input:
- Người dùng nhập nội dung mẫu in.

Output:
- Thêm mẫu nếu dữ liệu hợp lệ.
- Thông báo lỗi nếu dữ liệu không hợp lệ.

Các trường hợp:
- Mẫu hợp lệ: thêm vào danh sách.
- Mẫu rỗng: từ chối.
- Mẫu dài hơn 200 ký tự: từ chối.
- Mẫu sai ngoặc: từ chối và báo lỗi.

### Chức năng 3: Kiểm tra một mẫu

Input:
- Người dùng chọn chế độ kiểm tra.
- Người dùng nhập mẫu in.

Output:

Chế độ 1:
- Hợp lệ.
- Không hợp lệ.

Chế độ 2:
- Hợp lệ nếu mẫu đúng.
- Thông báo chi tiết nếu mẫu sai.

Các trường hợp đặc biệt:

1. `([)]`: sai thứ tự ngoặc, lỗi vị trí 3.
2. `"{" "}"`: hợp lệ vì ngoặc nằm trong chuỗi.
3. `a)(`: lỗi đóng ngoặc tại vị trí 2.
4. `{[(`: ngoặc mở gần cuối nhất ở vị trí 3.
5. Nháy kép chưa đóng: báo vị trí dấu nháy mở.

### Chức năng 4: Thoát

Input:
- Người dùng chọn 4.

Output:
- Hiển thị thông báo thoát chương trình.
- Kết thúc vòng lặp menu.

## 3. Thiết kế LinkedStack

LinkedStack được xây dựng bằng danh sách liên kết đơn.

Mỗi Node chứa:
- data: dữ liệu lưu trữ.
- next: liên kết tới Node tiếp theo.

Các phương thức:

- push(data): thêm phần tử vào đỉnh.
- pop(): lấy phần tử trên đỉnh.
- peek(): xem phần tử trên đỉnh.
- is_empty(): kiểm tra ngăn xếp rỗng.
- size(): trả về số lượng phần tử.

Khi kiểm tra mẫu:
- Gặp ngoặc mở thì push vào Stack.
- Gặp ngoặc đóng thì pop phần tử trên đỉnh.
- So sánh hai loại ngoặc.
- Nếu không khớp thì trả về lỗi ngay lập tức.

## 4. Luồng xử lý check_template

1. Tạo LinkedStack rỗng.
2. Duyệt từng ký tự từ trái sang phải.
3. Nếu gặp dấu nháy kép:
   - Bật hoặc tắt trạng thái trong chuỗi.
   - Bỏ qua các ký tự ngoặc bên trong chuỗi.
4. Nếu đang trong chuỗi thì tiếp tục.
5. Nếu gặp ngoặc mở thì push ký tự và vị trí vào Stack.
6. Nếu gặp ngoặc đóng:
   - Nếu Stack rỗng thì báo không có ngoặc mở.
   - Nếu Stack không rỗng thì pop.
   - Nếu hai loại ngoặc không khớp thì báo lỗi.
7. Sau khi duyệt hết:
   - Kiểm tra nháy kép chưa đóng.
   - Kiểm tra ngoặc mở chưa đóng.
8. Nếu không có lỗi thì trả về Hợp lệ.

## 5. Chạy tay check_template

### Trường hợp 1: Giảm (10%]

Chuỗi:

`Giảm (10%]`

Vị trí:
- G: 1
- i: 2
- ả: 3
- m: 4
- khoảng trắng: 5
- (: 6
- 1: 7
- 0: 8
- %: 9
- ]: 10

Quá trình:

| Ký tự | Vị trí | Ngăn xếp |
|---|---:|---|
| ( | 6 | [(, 6] |
| ] | 10 | Rỗng sau khi lấy phần tử |

Tại vị trí 10:
- Gặp dấu `]`.
- Lấy dấu `(` ở vị trí 6 ra khỏi Stack.
- Hai loại ngoặc không khớp.

Kết quả:

`Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`

### Trường hợp 2: ([)]

Chuỗi:

`([)]`

Quá trình:

| Ký tự | Vị trí | Ngăn xếp |
|---|---:|---|
| ( | 1 | [(, 1] |
| [ | 2 | [(, 1], [, 2] |
| ) | 3 | Không khớp, dừng |
 
Tại vị trí 3:
- Gặp dấu `)`.
- Phần tử trên đỉnh Stack là `[`.
- Dấu `)` phải khớp với `(`.
- Hai dấu không khớp.

Kết quả:

`Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`

## 6. Phân tích các bẫy dữ liệu

### Bẫy 1: Đúng số lượng nhưng sai thứ tự

Input:

`([)]`

Output:
- Không hợp lệ.
- Lỗi tại vị trí 3.

Nguyên nhân:
- Đếm số lượng ngoặc không phát hiện được thứ tự đóng mở sai.
- Cần sử dụng Stack để kiểm tra ngoặc gần nhất.

### Bẫy 2: Ngoặc bên trong nháy kép

Input:

`"{" "}"`

Output:
- Hợp lệ.

Nguyên nhân:
- Các ngoặc trong chuỗi ký tự không tham gia kiểm tra.
- Sử dụng biến in_string để xác định trạng thái.

### Bẫy 3: Lỗi đầu tiên

Input:

`a)(`

Output:
- Lỗi tại vị trí 2.

Nguyên nhân:
- Dấu `)` không có ngoặc mở tương ứng.
- Chương trình dừng kiểm tra ngay khi phát hiện lỗi.

### Bẫy 4: Nhiều ngoặc mở chưa đóng

Input:

`{[(`

Output:
- Vị trí 3: dấu '(' chưa được đóng.

Nguyên nhân:
- Stack lưu các ngoặc mở.
- Phần tử trên đỉnh là ngoặc mở gần cuối nhất.

### Bẫy 5: Dữ liệu không hợp lệ

Các trường hợp:
- Chuỗi rỗng.
- Chuỗi chỉ chứa khoảng trắng.
- Chuỗi dài hơn 200 ký tự.
- Nhập sai lựa chọn menu.

Cách xử lý:
- Kiểm tra dữ liệu trước khi thêm.
- Không thêm mẫu sai vào danh sách.
- Không kết thúc chương trình khi nhập sai menu.

## 7. Phân tích độ phức tạp Big-O

Gọi n là độ dài mẫu in.

### Thời gian

Duyệt chuỗi:
- Mỗi ký tự chỉ được kiểm tra một lần.
- Push và pop của LinkedStack có độ phức tạp O(1).

Vì vậy:

- Thời gian tốt nhất: O(1) khi phát hiện lỗi ngay đầu chuỗi.
- Thời gian trung bình: O(n).
- Thời gian xấu nhất: O(n).

### Bộ nhớ

Stack lưu các ngoặc mở chưa được đóng.

- Trường hợp không có ngoặc mở: O(1).
- Trường hợp nhiều ngoặc mở: O(n).
- Bộ nhớ lớn nhất khi mẫu chứa toàn ngoặc mở, ví dụ `((((((`.

Do đó:

Độ phức tạp bộ nhớ: O(n).

## 8. Kết luận

Chương trình sử dụng LinkedStack để kiểm tra đúng thứ tự đóng mở của ngoặc.

Ưu điểm:
- Phát hiện lỗi đầu tiên.
- Xác định chính xác vị trí lỗi.
- Xử lý được ngoặc lồng nhau.
- Bỏ qua ngoặc nằm trong nháy kép.
- Không thêm mẫu sai vào danh sách.
- Có kiểm thử các trường hợp biên.

Độ phức tạp:
- Thời gian: O(n).
- Bộ nhớ: O(n).

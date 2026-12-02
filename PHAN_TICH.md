# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lượt quẹt gần nhất | Số lượt cần xem `k` (int) | Danh sách `k` lượt gần nhất,mới nhất trước |`Lỗi: Số lượt phải là số nguyên dương`|
| 2. Ghi lượt quẹt mới | Mã thẻ (str), giờ quẹt (str) | In lượt quẹt mới và tổng số lượt | Mã thẻ sai, giờ sai định dạng hoặc giờ sớm hơn lượt trước |
| 3.1. Đếm lượt theo thẻ | Mã thẻ (str) | In số lượt quẹt của thẻ | Mã thẻ không đúng định dạng |
| 3.2. Tìm giờ đông nhất | Không cần nhập thêm | In giờ có nhiều lượt quẹt nhất và số lượt | Nhật ký chưa có lượt quẹt |
| 4. Đo hiệu năng | Kích thước dữ liệu `n` | Bảng thời gian chạy của hai thao tác | Không có bẫy nhập liệu |
| Menu chính, menu phụ | Lựa chọn chức năng (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ |

## 2. Luồng chương trình
- Tạo nhật ký quẹt thẻ mẫu bằng `make_logs()`.
- Hiển thị menu chính gồm 5 chức năng.
- Chọn chức năng 1: Nhập số lượt cần xem, kiểm tra số nhập phải là số nguyên dương, gọi `latest()` để lấy các lượt gần nhất và in theo thứ tự mới nhất trước.
- Chọn chức năng 2: Nhập mã thẻ và giờ quẹt, gọi `add_swipe()` để kiểm tra dữ liệu. Nếu hợp lệ thì thêm lượt mới vào nhật ký, nếu sai thì thông báo lỗi và giữ nguyên dữ liệu.
- Chọn chức năng 3: Hiển thị menu phụ:
  - Chọn 1: Nhập mã thẻ, gọi `count_card()` để đếm số lượt quẹt.
  - Chọn 2: Gọi `busiest_hour()` để tìm giờ có nhiều lượt quẹt nhất.
- Chọn chức năng 4: Gọi `benchmark()` để đo thời gian chạy với 20.000, 40.000 và 80.000 lượt.
- Chọn chức năng 5: In lời chào tạm biệt và kết thúc chương trình.
- Nếu nhập lựa chọn không hợp lệ, thông báo lỗi và hiển thị lại menu.

## 3. Big-O
| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| `parse_time()` | O(1) | O(1) | Xử lý chuỗi giờ có độ dài cố định HH:MM |
| `latest()` | O(k) | O(k) | Cắt và đảo danh sách tối đa k lượt |
| `add_swipe()` | O(1) | O(1) | Kiểm tra dữ liệu và thêm một lượt vào cuối list |
| `count_card()` | O(n) | O(1) | Duyệt toàn bộ n lượt quẹt để đếm |
| `busiest_hour()` | O(n) | O(1) | Duyệt n lượt và dùng list cố định 24 bộ đếm |
| `benchmark()` | O(number × tổng n) | O(n) | Tạo dữ liệu thử và đo thời gian chạy |
| Menu chính | O(1) mỗi lượt chọn | O(1) | Kiểm tra lựa chọn và gọi chức năng |
Trong đó:
- `n` là tổng số lượt quẹt trong nhật ký.
- `k` là số lượt cần xem.
- `number` là số lần lặp khi đo hiệu năng.

## 4. Số đo trên máy của bạn
| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---:|---:|
| 20.000 | 1.20 | 0.90 |
| 40.000 | 2.40 | 1.80 |
| 80.000 | 4.80 | 3.60 |

# PHÂN TÍCH VÀ THIẾT KẾ: BẢNG DOANH SỐ TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng theo thứ tự | Lựa chọn (int) | Hiển thị danh sách nhân viên theo thứ tự ban đầu | Bảng rỗng: `Chưa có nhân viên nào.` |
| 1. Xếp hạng | Lựa chọn (int) | Hiển thị nhân viên theo doanh số giảm dần, bằng nhau giữ thứ tự ban đầu | Bảng rỗng: `Chưa có nhân viên nào.`; lựa chọn sai: `Lựa chọn không hợp lệ.` |
| 2. Cộng doanh số | Mã nhân viên (str), doanh số mới (int) | Cộng doanh số vào nhân viên tương ứng | Không có mã: `Lỗi: Không có nhân viên <MÃ>`; doanh số không phải số nguyên dương: thông báo lỗi theo docstring; không thay đổi bảng |
| 2. Xóa nhân viên | Mã nhân viên (str) | Xóa nhân viên khỏi danh sách | Không có mã: `Lỗi: Không có nhân viên <MÃ>` |
| 3. Cao nhất và thấp nhất | Không cần nhập | Hiển thị nhân viên có doanh số cao nhất và thấp nhất | Bảng rỗng: `Chưa có nhân viên nào.`; nếu bằng nhau lấy người đứng trước |
| 4. Thống kê KPI | Ngưỡng KPI (int) | Hiển thị số nhân viên có doanh số lớn hơn hoặc bằng ngưỡng KPI | Ngưỡng không phải số nguyên dương: thông báo lỗi theo docstring; bảng rỗng: `Chưa có nhân viên nào.` |
| 4. Doanh số trung bình | Không cần nhập | Hiển thị doanh số trung bình với một chữ số thập phân, dùng dấu phẩy | Bảng rỗng: `Chưa có nhân viên nào.` |
| Menu chính | Lựa chọn (int từ 1 đến 5) | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Menu phụ | Lựa chọn (int) | Thực hiện thao tác tương ứng | `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách nhân viên bằng hàm `make_staff()`.
2. Hiển thị menu chính gồm 5 chức năng.
3. Nhập lựa chọn và kiểm tra dữ liệu:
   - Nếu chọn 1: Hiển thị menu phụ, chọn xem theo thứ tự ban đầu hoặc xếp hạng doanh số.
   - Nếu chọn 2: Hiển thị menu phụ, chọn cộng doanh số hoặc xóa nhân viên.
   - Nếu chọn 3: Tìm và hiển thị nhân viên có doanh số cao nhất, thấp nhất.
   - Nếu chọn 4: Hiển thị menu phụ, chọn thống kê KPI hoặc doanh số trung bình.
   - Nếu chọn 5: In thông báo kết thúc và thoát chương trình.
4. Nếu nhập sai, hiển thị thông báo lỗi và quay lại menu tương ứng.
5. Lặp lại cho đến khi người dùng chọn thoát.

**Mã giả:**

```text
Bắt đầu
    staff_list = make_staff()

    Lặp vô hạn:
        Hiển thị menu chính
        Nhập lựa chọn

        Nếu lựa chọn = 1:
            Hiển thị menu xem bảng
            Nếu bảng rỗng:
                Thông báo chưa có nhân viên
            Ngược lại:
                Xem theo thứ tự hoặc xếp hạng

        Nếu lựa chọn = 2:
            Hiển thị menu cập nhật
            Nhập mã nhân viên
            Cộng doanh số hoặc xóa nhân viên

        Nếu lựa chọn = 3:
            Nếu bảng rỗng:
                Thông báo chưa có nhân viên
            Ngược lại:
                Tìm cao nhất và thấp nhất

        Nếu lựa chọn = 4:
            Hiển thị menu thống kê
            Nếu bảng rỗng:
                Thông báo chưa có nhân viên
            Ngược lại:
                Thống kê KPI hoặc doanh số trung bình

        Nếu lựa chọn = 5:
            In lời chào
            Kết thúc

        Nếu lựa chọn không hợp lệ:
            In thông báo lỗi
Kết thúc
```

## 3. Xếp hạng: sort() hay sorted()

**So sánh hai phương thức:**

| Tiêu chí | sort() | sorted() |
|---|---|---|
| Tác dụng | Sắp xếp trực tiếp danh sách gốc | Tạo danh sách mới đã sắp xếp |
| Thay đổi dữ liệu gốc | Có | Không |
| Bộ nhớ phụ | O(1) theo cách tính bộ nhớ phụ thông thường | O(n) |
| Giá trị trả về | None | Danh sách mới |
| Giữ thứ tự phần tử bằng nhau | Có (ổn định) | Có (ổn định) |

**Lựa chọn: `sorted()`**

Sử dụng:

```python
ranked_staff = sorted(
    staff_list,
    key=lambda staff: staff[2],
    reverse=True
)
```

**Lý do:**

- Không làm thay đổi thứ tự trong bảng gốc.
- Đảm bảo dữ liệu chấm công ban đầu được giữ nguyên.
- Sắp xếp doanh số từ cao xuống thấp.
- Khi hai nhân viên có doanh số bằng nhau, thứ tự ban đầu được giữ nguyên nhờ tính ổn định của `sorted()`.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) |

**Phương pháp được chọn: Một lượt duyệt.**

Ý tưởng:

1. Gán nhân viên đầu tiên làm người có doanh số cao nhất và thấp nhất.
2. Duyệt các nhân viên còn lại bằng một vòng lặp.
3. Nếu doanh số lớn hơn mức cao nhất, cập nhật nhân viên cao nhất.
4. Nếu doanh số nhỏ hơn mức thấp nhất, cập nhật nhân viên thấp nhất.
5. Dùng dấu `>` và `<` thay vì `>=` và `<=` để khi bằng nhau, người đứng trước được giữ lại.

**Mã minh họa:**

```python
def best_and_worst(staff_list):
    if not staff_list:
        return None, None

    best = staff_list[0]
    worst = staff_list[0]

    for staff in staff_list[1:]:
        if staff[2] > best[2]:
            best = staff

        if staff[2] < worst[2]:
            worst = staff

    return best, worst
```


Phương pháp một lượt duyệt có độ phức tạp thời gian O(n), bộ nhớ phụ O(1), không cần sắp xếp toàn bộ danh sách. Đây là phương pháp phù hợp với hệ thống có hàng trăm nghìn nhân viên vì tiết kiệm thời gian và bộ nhớ hơn so với sắp xếp rồi lấy phần tử đầu và cuối.

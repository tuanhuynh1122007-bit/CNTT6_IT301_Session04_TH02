# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | `principal` (`str` -> `int` từ `1.000.000` đến `10.000.000.000`), `rate_bp` (`str` -> `int` từ `0` đến `2000`, tối đa 2 chữ số thập phân) | `Đã lưu: gửi <tiền>, lãi <lãi>%/năm.` | Bẫy 4: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000` hoặc `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân` |
| 2. Số dư sau n tháng | `months` (`str` -> `int` từ `1` đến `600`) | `Sau <n> tháng: <số dư>` | Chưa nhập mục 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Bẫy 4: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| 3. Số tháng để đạt mục tiêu | `target` (`str` -> `int` từ `1.000.000` đến `10.000.000.000`) | `Cần <k> tháng để đạt <tiền>.` (Bẫy 3: `target <= principal` -> `<k> = 0`) | Chưa nhập mục 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Bẫy 1 (lãi tháng `== 0`): `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`; Bẫy 2 (`> 600` tháng): `Lỗi: Cần hơn 600 tháng để đạt mục tiêu`; Bẫy 4: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000` |
| 4. Bảng số dư cuối mỗi năm | `years` (`str` -> `int` từ `1` đến `50`) | Từng dòng `Năm <i>: <tiền>` (`i` từ `1` đến `years`) | Chưa nhập mục 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Bẫy 4: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| Menu (chức năng 5 & điều hướng) | `choice` (`str`, `"1"`–`"5"`) | `1`–`4` thực hiện chức năng và lặp lại menu; `5` in `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` và thoát | Bẫy 4 (`abc`, `0`, `6`, Enter rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo principal = None, rate_bp = None
2. Lặp vô hạn:
   a. Gọi show_menu() in menu chính 5 lựa chọn
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip()
   c. Nếu choice == "5":
        In "Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!" và thoát vòng lặp
   d. Nếu choice không thuộc {"1", "2", "3", "4"}:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." rồi quay lại bước 2
   e. Nếu choice == "1":
        Trong try/except ValueError: đọc parse_money và parse_rate;
        chỉ cập nhật principal, rate_bp khi cả hai đều hợp lệ và in "Đã lưu: ..."
        Nếu lỗi -> in "Lỗi: <thông báo>"
   f. Nếu principal is None hoặc rate_bp is None:
        In "Chưa nhập tiền gửi và lãi suất (chức năng 1)." rồi quay lại bước 2
   g. Trong try/except ValueError:
        - "2": đọc số tháng (1..600), gọi balance_after, in "Sau <n> tháng: <tiền>"
        - "3": đọc mục tiêu (parse_money), gọi months_to_reach, in "Cần <k> tháng để đạt <tiền>."
        - "4": đọc số năm (1..50), gọi yearly_table, in từng dòng "Năm <i>: <tiền>"
      Nếu lỗi -> in "Lỗi: <thông báo>"
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after` | `months <= 0` trả về `principal` | Tính `monthly_interest = principal * rate_bp // 120000`, gọi `balance_after(principal + monthly_interest, rate_bp, months - 1)` | Ở mỗi bước, `months` giảm đi `1`, luôn tiến tới `0` sau đúng `months` lần gọi (kể cả khi `rate_bp == 0` hoặc lãi bằng `0`). |
| `months_to_reach` | 1) `principal >= target` trả `months`; 2) `months >= MAX_MONTHS` (`600`) báo `ValueError`; 3) `monthly_interest <= 0` báo `ValueError` | Gọi `months_to_reach(principal + monthly_interest, rate_bp, target, months + 1)` | Nếu đã đạt mục tiêu thì dừng ngay (`0` tháng); nếu lãi tháng `<= 0` thì báo lỗi và dừng ngay ở lần gọi đầu tiên (không đệ quy vô hạn); nếu lãi `>= 1` thì `months` tăng `1` mỗi bước nên chắc chắn đạt `target` hoặc chạm chặn `months == 600`. |
| `yearly_table` | `years <= 0` trả về `[]` | Tính số dư cuối năm tiếp theo `year_end_balance = balance_after(principal, rate_bp, 12)`, trả về `[year_end_balance] + yearly_table(year_end_balance, rate_bp, years - 1)` | Ở mỗi bước, `years` giảm đi `1`, luôn tiến về `0` (kể cả khi lãi bằng `0`); mỗi lần gọi `balance_after(..., 12)` cũng chỉ đi sâu `12` tầng rồi trả về. |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

- Hàm `months_to_reach` tăng biến `months` từ `0` lên tối đa `600`, nên cần tối đa **`601`** tầng gọi hàm (tính cả lời gọi ban đầu ở `months = 0` và lời gọi dừng/báo lỗi ở `months = 600`). Tương tự, `balance_after` với tối đa `600` tháng cũng dùng tối đa `601` tầng, còn `yearly_table` với tối đa `50` năm chỉ đạt độ sâu đồng thời tối đa `50 + 12 = 62` tầng.
- Giới hạn ngăn xếp đệ quy mặc định của Python (`sys.getrecursionlimit()`) là **`1.000`** khung gọi. Nếu không giới hạn `MAX_MONTHS = 600` (ví dụ gửi `1.000.000đ` với lãi suất rất nhỏ `0,1%/năm` để đạt `10.000.000.000đ`), số tháng cần thiết sẽ vượt quá `1.000` và làm chương trình bị sập với lỗi `RecursionError: maximum recursion depth exceeded`.
- Nhờ đặt giới hạn `MAX_MONTHS = 600` (tương đương 50 năm) và kiểm tra `months >= MAX_MONTHS` trước khi đệ quy sang tháng thứ `601`, độ sâu ngăn xếp luôn bị chặn dưới `601 < 1.000`, tránh hoàn toàn lỗi `RecursionError`.

# Phân tích và thiết kế chương trình Lắc xu Shopee

## 1. Đầu vào và đầu ra

| Chức năng | Đầu vào | Kết quả | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Ghi lượt | Chuỗi mã người dùng gồm từ 1 đến 6 chữ số. | Thêm mã dạng số nguyên vào cuối danh sách lượt. Ví dụ, nhập `000999` thì in `Đã ghi lượt của 000999. Tổng 9 lượt.` | Mã `0` và `999999` đều hợp lệ. Nếu mã trống, có chữ, âm hoặc vượt giới hạn, in `Lỗi: Mã người dùng phải là số từ 0 đến 999999`. |
| 2. Danh sách người chơi | Danh sách lượt và lựa chọn giải pháp 1 hoặc 2. | In tổng số người và tối đa 10 mã đầu, mỗi mã đủ 6 chữ số. | Một người lắc nhiều lần chỉ xuất hiện ở lần đầu. Danh sách lượt rỗng thì cả hai hàm trả `[]`. Chọn sai giải pháp thì in `Lựa chọn không hợp lệ.` |
| 3. Đếm số lượt | Danh sách lượt và mã cần tìm. | In số lượt của mã đó, ví dụ `100245 đã lắc 3 lượt.` | Mã hợp lệ chưa tham gia thì có 0 lượt. Mã nhập sai dùng cùng thông báo ở mục 1. |
| 4. Đo hai giải pháp | Ba kích thước 2.000, 4.000 và 8.000 lượt. | In số mili giây mỗi giải pháp cần để lọc người chơi. | Kiểm tra riêng với 300.000 lượt, giải pháp 2 lọc đúng 150.001 người chơi trong chưa đến 1 giây. |
| 5. Thoát | Lựa chọn `5`. | In `Đã khóa minigame. Tạm biệt!` rồi dừng. | Chọn ngoài 1–5 thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Gọi `make_turns()` một lần để có 8 lượt mẫu.
2. Hiện menu và đọc lựa chọn. Mục 1 thêm lượt vào danh sách đang có. Mục 2 cho chọn cách lọc rồi in kết quả. Mục 3 đếm số lượt của mã vừa nhập. Mục 4 tạo dữ liệu giả để đo.
3. Sau mỗi thao tác hoặc lỗi nhập liệu, hiện lại menu. Khi chọn mục 5, dừng vòng lặp.

## 3. Hai giải pháp

### Giải pháp 1

Duyệt từng lượt từ đầu đến cuối. Với mỗi mã, dò trong danh sách người chơi đã tìm được. Nếu mã chưa có thì thêm vào cuối.

```text
Tạo danh sách kết quả rỗng
Với mỗi mã trong danh sách lượt
    Nếu mã chưa có trong kết quả
        Thêm mã vào cuối kết quả
Trả danh sách kết quả
```

Trường hợp xấu nhất là cả `n` lượt đều có mã khác nhau. Lượt đầu dò 0 phần tử, lượt sau dò 1 phần tử, đến lượt cuối dò `n - 1` phần tử. Tổng là `0 + 1 + … + (n - 1) = n(n - 1) / 2`, nên thời gian là `O(n²)`.

### Giải pháp 2

Mã là số nguyên trong khoảng 0 đến 999999, nên có thể dùng **chính mã làm chỉ số** trong danh sách đánh dấu. Ví dụ, mã 3 dùng ô số 3. Khi gặp mã lần đầu, đánh dấu ô đó và thêm mã vào kết quả. Khi gặp lại, ô đã được đánh dấu nên bỏ qua.

```text
Nếu không có lượt nào thì trả danh sách rỗng
Tạo danh sách kết quả rỗng
Tạo 1.000.000 ô đánh dấu, ban đầu đều là False
Với mỗi mã trong danh sách lượt
    Nếu ô tại chỉ số mã đang là False
        Đổi ô đó thành True
        Thêm mã vào cuối kết quả
Trả danh sách kết quả
```

Cả hai cách đều đọc theo thứ tự lượt ban đầu, nên giữ đúng thứ tự xuất hiện lần đầu và giữ nguyên danh sách lượt.

### Chạy tay trên 8 lượt mẫu

| Lượt | Mã | Giải pháp 1 | Giải pháp 2 | Kết quả sau lượt này |
|---:|---|---|---|---|
| 1 | 100245 | Chưa có, thêm | Ô chưa đánh dấu, đánh dấu và thêm | `[100245]` |
| 2 | 532001 | Chưa có, thêm | Ô chưa đánh dấu, đánh dấu và thêm | `[100245, 532001]` |
| 3 | 100245 | Đã có, bỏ qua | Ô đã đánh dấu, bỏ qua | `[100245, 532001]` |
| 4 | 777777 | Chưa có, thêm | Ô chưa đánh dấu, đánh dấu và thêm | `[100245, 532001, 777777]` |
| 5 | 532001 | Đã có, bỏ qua | Ô đã đánh dấu, bỏ qua | `[100245, 532001, 777777]` |
| 6 | 100245 | Đã có, bỏ qua | Ô đã đánh dấu, bỏ qua | `[100245, 532001, 777777]` |
| 7 | 000003 | Chưa có, thêm | Ô số 3 chưa đánh dấu, đánh dấu và thêm | `[100245, 532001, 777777, 3]` |
| 8 | 888120 | Chưa có, thêm | Ô chưa đánh dấu, đánh dấu và thêm | `[100245, 532001, 777777, 3, 888120]` |

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Xấu nhất `O(n²)`. Đo 8.000 lượt mất 55,01 ms. | `O(M + n)`, với `M` là số ô đánh dấu. Tạo `M` ô rồi duyệt `n` lượt. Đo 8.000 lượt mất 2,58 ms. |
| Bộ nhớ phụ | `O(1)` nếu tính riêng phần ngoài danh sách kết quả. | `O(M)` ngoài danh sách kết quả. Đo bằng `sys.getsizeof`, danh sách đánh dấu tốn 8.000.056 byte, khoảng 8 MB. |
| Dễ đọc | Dễ hiểu vì chỉ cần xem mã đã có trong kết quả chưa. | Cần hiểu vì sao có thể dùng mã làm chỉ số. |
| Dễ bảo trì | Cách dò giữ nguyên khi giới hạn mã thay đổi. | Cần kiểm tra giới hạn mã. Nếu giới hạn tăng, danh sách đánh dấu cũng lớn hơn. |
| Phù hợp đợt 12.12 | Hợp với danh sách nhỏ. Khi lượt tăng, số lần dò tăng nhanh. | Hợp với nhiều lượt. Đo 300.000 lượt mất khoảng 9,79 ms trên máy này. |

Máy đo dùng Intel Core i7-13620H, Windows 11 và Python 3.12.10. Mỗi số trong bảng là trung bình của 3 lần chạy trên dữ liệu đã tạo sẵn, dùng đúng ba kích thước của mục 4.

| Số lượt | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 2.000 | 3,43 | 2,19 |
| 4.000 | 13,79 | 2,26 |
| 8.000 | 55,01 | 2,58 |

Em chọn giải pháp 2 cho đợt 12.12. Mỗi lượt chỉ cần xem một ô đánh dấu. Khoảng 8 MB bộ nhớ thêm giúp chương trình lọc được danh sách lớn nhanh hơn.

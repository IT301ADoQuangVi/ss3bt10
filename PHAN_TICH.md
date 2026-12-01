# PHÂN TÍCH

## 1. Input / Output

- Top k: nhập k nguyên dương, in tối đa k người theo điểm giảm dần. k sai: báo lỗi; k lớn hơn số người: in hết; bảng rỗng: không có dòng.
- Cập nhật: nhập tên và điểm nguyên -100..100. Tên không phân biệt hoa thường. Không có tên hoặc điểm sai: báo lỗi, không đổi điểm. Điểm sau trận không âm.
- Tra hạng: nhập tên, in hạng/tổng số người/điểm; không có tên thì báo không tìm thấy.
- Benchmark: đo bản cũ và mới với 500, 1.000, 2.000 người.
- Thoát: in lời chào kết thúc.
- Bằng điểm: người đăng ký trước đứng trước. Danh sách rỗng và k lớn hơn số người đều xử lý được.

## 2. Hai cách tìm top và hạng

- Bản cũ: mỗi lượt quét tìm người điểm cao nhất rồi xóa khỏi bản sao. Top k khoảng O(k*n), top toàn bảng O(n²). rank_slow dựng cả bảng rồi tìm tên nên O(n²).
- top_fast: dùng sorted theo điểm giảm dần. sorted ổn định nên người bằng điểm giữ thứ tự đăng ký. O(n log n), không đổi list gốc.
- rank_fast: tìm người cần tra, rồi đếm người có điểm cao hơn và người bằng điểm nhưng đăng ký trước. O(n), không sắp xếp, không đổi list.

## 3. So sánh

| Tiêu chí | Bản cũ | Bản mới |
|---|---|---|
| Tốc độ | O(n²) | top O(n log n), rank O(n) |
| Bộ nhớ phụ | O(n) | top O(n), rank O(1) |
| Dễ đọc | Dễ hiểu nhưng nhiều vòng | Ngắn, rõ |
| Bảo trì | Tốn thời gian khi dữ liệu lớn | Dễ sửa |
| Phù hợp | Lô nhỏ | Hàng trăm nghìn người |

Số tham khảo trong đề (ms):

| n | Bản cũ | Bản mới |
|---|---:|---:|
| 500 | 4.9 | 0.04 |
| 1.000 | 19.6 | 0.08 |
| 2.000 | 78.8 | 0.17 |

Máy thực tế có thể khác; chạy chức năng 4 để lấy số đo trên máy mình.

## 4. Timsort

Python dùng Timsort cho `sorted` và `.sort()`. Sort ổn định nghĩa là phần tử bằng khóa vẫn giữ thứ tự ban đầu. Vì vậy top_fast giữ đúng thứ tự đăng ký khi bằng điểm.

Timsort nhận ra các đoạn đã tăng/giảm sẵn (run), rồi ghép chúng. Dữ liệu gần có thứ tự cần ít thao tác hơn dữ liệu ngẫu nhiên.

Nguồn:
- Python Sorting HOWTO: https://docs.python.org/3/howto/sorting.html
- CPython list sort: https://github.com/python/cpython/blob/main/Objects/listsort.txt

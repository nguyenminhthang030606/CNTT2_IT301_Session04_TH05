
# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem số dư | Danh sách (list) | Số dư, cách tính và khoản chi lớn nhất nếu không quá 500 giao dịch | Không có khoản chi |
| Nạp hoặc chi | Loại (str), số tiền (int) | Mã giao dịch và số dư mới | Sai loại, sai số tiền hoặc số dư không đủ |
| Nạp lịch sử dài | 20.000 giao dịch giả lập | Thêm giao dịch vào lịch sử | Chuyển sang tính bằng vòng lặp |
| Đo hiệu năng | n = 200, 400, 800 | Bảng thời gian thực hiện | RecursionError với 5.000 giao dịch |
| Thoát | Lựa chọn 5 | Kết thúc chương trình | Không có |
| Menu | Lựa chọn 1-5 | Chạy chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Chi bằng số dư vẫn hợp lệ.
Dữ liệu sai không làm thay đổi lịch sử.
Khoản chi bằng nhau thì lấy khoản đứng trước.
Không có khoản chi thì largest_spend trả về None.

## 2. Luồng chương trình

 Khởi tạo danh sách giao dịch mẫu.
Hiển thị menu và nhập lựa chọn.
Kiểm tra dữ liệu và thực hiện chức năng.
Nếu số giao dịch <= 500 thì tính số dư bằng đệ quy.
Nếu số giao dịch > 500 thì dùng vòng lặp.
Báo lỗi nếu dữ liệu sai.
Quay lại menu cho đến khi chọn 5.

## 3. Call stack của net_rec
Hình call stack với 3 giao dịch:
NAP: 100000, CHI: 30000, NAP: 50000.
net_rec(txs, 0)
    100000 + net_rec(txs, 1)
        -30000 + net_rec(txs, 2)
            50000 + net_rec(txs, 3)
                return 0
Kết quả trả về:
net_rec(txs, 3) = 0
net_rec(txs, 2) = 50000
net_rec(txs, 1) = 20000
net_rec(txs, 0) = 120000
Số khung cùng lúc với n giao dịch, bộ nhớ phụ:
Có n + 1 khung đệ quy.
Bộ nhớ phụ O(n).
sys.getrecursionlimit() trong môi trường thử nghiệm: 1000.
Với 5.000 giao dịch, độ sâu đệ quy vượt giới hạn nên xảy ra RecursionError.
## 4. Đệ quy và vòng lặp
Phiên bản Python, máy đo: Python 3.13.5, Linux x86_64.
| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.023 | 0.008 |
| 400 | 0.054 | 0.016 |
| 800 | 0.124 | 0.031 |
| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | O(n), thực tế chậm hơn | O(n), thực tế nhanh hơn |
| Bộ nhớ phụ | O(n) | O(1) |
| An toàn với lịch sử dài | Có thể gặp RecursionError | Không bị giới hạn đệ quy |
Vì sao không tăng giới hạn đệ quy:
Tăng giới hạn đệ quy vẫn gây tốn bộ nhớ stack và có nguy cơ làm chương trình bị sập. Dùng vòng lặp giúp tiết kiệm bộ nhớ và xử lý lịch sử dài ổn định hơn.

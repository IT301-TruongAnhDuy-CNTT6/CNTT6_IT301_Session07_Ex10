# Phân tích và thiết kế: lịch sử "Nghe gần đây"

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `record(code, title)` | `code`: chuỗi; `title`: chuỗi | Bài mới: `Đã ghi: MÃ_BÀI - TÊN_BÀI`; bài đã có: `Đã đưa lên đầu: MÃ_BÀI - TÊN_BÀI` | Mã và tên thừa khoảng trắng được chuẩn hóa; mã đổi thành chữ hoa. Bài đang ở đầu: `Bài MÃ_BÀI đang ở đầu lịch sử.`. Vượt `limit`: `Đã ghi: ... (bỏ bài cũ nhất: ...)` |
| `remove_song(code)` | `code`: chuỗi | `Đã xóa khỏi lịch sử: MÃ_BÀI - TÊN_BÀI` | Mã được bỏ khoảng trắng và đổi chữ hoa; không tìm thấy: `Không tìm thấy bài MÃ_BÀI trong lịch sử.`. Xóa ở đầu, giữa, cuối hoặc node duy nhất đều cập nhật liên kết và `size` |
| `to_lines()` | Không có | List chuỗi đánh số từ 1, đi từ `head` theo `next` | Lịch sử rỗng: `["Chưa có lịch sử nghe."]` |
| `to_lines_oldest_first()` | Không có | List chuỗi đánh số từ 1, đi từ `tail` theo `prev` | Lịch sử rỗng: `["Chưa có lịch sử nghe."]` |

## 2. Giải pháp

Cách tổ chức mã để không lặp các đoạn sửa liên kết:

Dùng phương thức phụ `_detach(node)` để gỡ một node khỏi danh sách và cập nhật `head`, `tail`, `prev`, `next`, `size`. Dùng `_add_first(node)` để đưa một node có sẵn lên đầu và cập nhật liên kết cùng `size`. `record` dùng lại hai phương thức này khi nghe lại bài cũ; `remove_song` dùng `_detach` khi xóa bài.

Hình vẽ bốn trường hợp gỡ node và các liên kết phải sửa:

**Node ở đầu:**

```text
Trước: head -> [A] <-> [B] <-> [C] <- tail
Sau:   head ------> [B] <-> [C] <- tail
```

**Node ở giữa:**

```text
Trước: head -> [A] <-> [B] <-> [C] <- tail
Sau:   head -> [A] <----------> [C] <- tail
```

**Node ở cuối:**

```text
Trước: head -> [A] <-> [B] <-> [C] <- tail
Sau:   head -> [A] <-> [B] <- tail
```

**Node duy nhất:**

```text
Trước: head, tail -> [A]
Sau:   head = None, tail = None
```

| Trường hợp | Liên kết phải sửa |
|---|---|
| Node ở đầu | `head = node.next`; nếu có node kế tiếp thì đặt `node.next.prev = None`; nếu là node duy nhất thì `tail = None` |
| Node ở giữa | `node.prev.next = node.next` và `node.next.prev = node.prev` |
| Node ở cuối | `tail = node.prev`; nếu có node trước thì đặt `node.prev.next = None` |
| Node duy nhất | Đặt `head = None` và `tail = None` |

Sau khi gỡ node, đặt `node.prev = None`, `node.next = None` và giảm `size` đi 1.

## 3. Mã giả của record (đủ bốn nhánh)

1. Chuẩn hóa `code` bằng cách bỏ khoảng trắng hai đầu và chuyển thành chữ hoa; bỏ khoảng trắng hai đầu của `title`.
2. Tạo chuỗi `MÃ_BÀI - TÊN_BÀI` và tìm node có mã tương ứng.
3. Nếu tìm thấy node và node đang là `head`, giữ nguyên danh sách và trả về `Bài MÃ_BÀI đang ở đầu lịch sử.`.
4. Nếu tìm thấy node nhưng không ở đầu, dùng `_detach(node)` rồi `_add_first(node)`, giữ nguyên số bài và trả về `Đã đưa lên đầu: ...`.
5. Nếu không tìm thấy, tạo node mới và dùng `_add_first(node)`.
6. Nếu `size` vượt `limit`, lưu nội dung `tail`, dùng `_detach(tail)` để bỏ bài cũ nhất và trả về thông báo có phần `(bỏ bài cũ nhất: ...)`.
7. Nếu không vượt giới hạn, trả về `Đã ghi: ...`.

## 4. Big-O thời gian (n là số bài trong lịch sử)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `record` | O(n) | Phải tìm bài theo mã trong trường hợp xấu nhất; thao tác gỡ, thêm đầu và bỏ tail đều O(1) |
| `remove_song` | O(n) | Phải tìm node theo mã; khi tìm thấy, gỡ node bằng cách sửa liên kết O(1) |
| `to_lines` | O(n) | Duyệt tất cả node từ `head` đến `tail` |
| `to_lines_oldest_first` | O(n) | Duyệt tất cả node từ `tail` về `head` |

Trong `record`: bước O(n) là tìm node theo mã; bước O(1) là gỡ node, đưa node lên đầu, thêm node mới và bỏ node ở `tail` khi vượt giới hạn.

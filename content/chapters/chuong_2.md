# Chương 2: Tầng Ứng dụng (*Application Layer*)

> Giáo trình ôn tập chi tiết theo toàn bộ **144 slide** gồm `ChuongII.1.pdf` (63 slide), `ChuongII.2.pdf` (36 slide) và `ChuongII.3.pdf` (45 slide) học phần **CO3093 - Mạng máy tính** (ĐH Bách Khoa — ĐHQG-HCM).

## 1. Nguyên lý Ứng dụng Mạng & Dịch vụ Tầng Vận chuyển

### 1.1. Lập trình ứng dụng mạng & Hai kiến trúc cốt lõi
- Lập trình viên viết mã ứng dụng chạy trên các **hệ thống đầu cuối (*end systems / hosts*)** ở biên mạng — **KHÔNG** viết mã người dùng cho router/switch ở lõi mạng. Điều này giúp ứng dụng mới phát triển và triển khai cực nhanh.
- **So sánh kiến trúc Client-Server vs. Peer-to-Peer (P2P):**

| Tiêu chí | Client-Server (HTTP, IMAP, FTP) | Peer-to-Peer / P2P (BitTorrent) |
| :--- | :--- | :--- |
| **Server trung tâm** | **Luôn bật (*always-on*)**, IP tĩnh cố định, thường đặt tại Data Center | Không phụ thuộc server luôn bật |
| **Giao tiếp** | Clients kết nối ngắt quãng, IP động, **không** giao tiếp trực tiếp với nhau | Các **peers** giao tiếp trực tiếp với nhau (vừa là client vừa là server) |
| **Khả năng mở rộng** | Tốn kém nâng cấp Data Center khi số client tăng | **Tự mở rộng (*self-scalability*)** — peer mới vừa tăng nhu cầu vừa đóng góp upload |
| **Quản lý** | Tập trung, dễ phát triển & bảo mật | Phức tạp hơn do IP động & kết nối ngắt quãng |

### 1.2. Giao tiếp tiến trình, Socket & Định địa chỉ
- **Cùng host:** Hai tiến trình giao tiếp qua *inter-process communication* (do HĐH quản lý).
- **Khác host:** Trao đổi **thông điệp (*messages*)** qua mạng.
  - *Client process:* Khởi tạo liên lạc.
  - *Server process:* Chờ được liên hệ.
- **Socket (Ẩn dụ cánh cửa):** Là API nằm giữa tầng Ứng dụng (*do lập trình viên kiểm soát*) và tầng Vận chuyển (*do HĐH kiểm soát*).
- **Định danh một tiến trình đích:** Địa chỉ IP **chưa đủ** vì 1 host chạy nhiều tiến trình → bắt buộc phải có cặp **`(IP Address, Port Number)`**. Ví dụ: HTTP port `80`, HTTPS port `443`, SMTP port `25`, DNS port `53`, FTP control `21` / data `20`.

### 1.3. Yêu cầu ứng dụng & Dịch vụ TCP vs. UDP

| Loại ứng dụng | Mất dữ liệu (*Loss*) | Băng thông (*Throughput*) | Thời gian thực (*Timing*) |
| :--- | :--- | :--- | :--- |
| Web (HTTP), FTP, Email | **Không được phép** (*No loss*) | Co giãn (*Elastic*) | Không khắt khe |
| Streaming Audio/Video (DASH) | Chấp nhận mất ít | Tối thiểu `10 Kbps – 5 Mbps` | Có (vài giây) |
| Game tương tác / VoIP | Chấp nhận mất ít | Vài Kbps – Mbps | Độ trễ `< 100 ms` |

- **TCP cung cấp:** Truyền **tin cậy** (*reliable*), **kiểm soát luồng** (*flow control*), **kiểm soát tắc nghẽn** (*congestion control*), **hướng kết nối** (*connection-oriented*). **KHÔNG** cung cấp đảm bảo thời gian/độ trễ tối thiểu, băng thông tối thiểu hay bảo mật (phải kết hợp TLS/SSL).
- **UDP cung cấp:** Truyền **không tin cậy**, không thiết lập kết nối, không kiểm soát luồng/tắc nghẽn → **độ trễ cực thấp**, phù hợp DNS, game thời gian thực, VoIP.

## 2. Web & Giao thức HTTP (1.0, 1.1, 2, 3 & QUIC)

### 2.1. Tổng quan Web, URL & Tính *Stateless*
- Một trang web gồm **1 file HTML gốc (*base HTML*)** tham chiếu đến nhiều đối tượng (*objects*: ảnh JPEG, CSS, JS, audio...) có thể lưu trên nhiều server khác nhau.
- **URL:** `http://www.someschool.edu:8080/someDept/pic.gif` gồm **Hostname** (`www.someschool.edu`), **Port** (mặc định `80`), và **Path name** (`/someDept/pic.gif`).
- **HTTP** dùng **TCP (cổng 80)** và là giao thức **không trạng thái (*stateless*)** — server không ghi nhớ lịch sử các yêu cầu trước của client (khác với giao thức *stateful* phức tạp khi xảy ra crash giữa giao dịch).

### 2.2. Non-persistent HTTP vs. Persistent HTTP & Công thức RTT
- **RTT (*Round-Trip Time*):** Thời gian để một gói tin nhỏ đi từ client tới server và quay về.
- **Non-persistent HTTP (HTTP/1.0):** Mỗi đối tượng mở **1 kết nối TCP riêng**, gửi 1 request, nhận 1 response rồi đóng.
  - Nếu trang có **1 HTML gốc + 10 ảnh** → cần **$11$ kết nối TCP**.
  - Thời gian phản hồi cho mỗi đối tượng:
    $$T_{\text{non-persistent}} = 2\cdot\text{RTT} + t_{\text{transmission}}$$
    *(1 RTT mở kết nối TCP + 1 RTT gửi HTTP request & nhận byte đầu response + thời gian truyền file)*.
- **Persistent HTTP (HTTP/1.1):** Giữ nguyên kết nối TCP mở sau response; nhiều đối tượng truyền chung trên 1 kết nối TCP → giảm OS overhead và chỉ tốn ít nhất **1 RTT** cho các đối tượng tham chiếu tiếp theo (nếu có pipelining).

### 2.3. Định dạng bản tin HTTP, Phương thức & Mã trạng thái
- **HTTP Request (định dạng ASCII, kết thúc header bằng `\r\n` dòng trống):**
  ```http
  GET /somedir/page.html HTTP/1.1
  Host: www.someschool.edu
  User-agent: Mozilla/5.0
  Connection: close
  ```
- **Các phương thức phổ biến:**
  - `GET`: Lấy tài nguyên (dữ liệu form truyền qua URL sau dấu `?`; **có thể cache và bookmark**).
  - `POST`: Gửi dữ liệu form nằm trong **entity body** (dùng cho mật khẩu, dữ liệu lớn).
  - `HEAD`: Chỉ yêu cầu phần **headers** (không lấy thân đối tượng).
  - `PUT`: Tải lên/ghi đè đối tượng tại URL chỉ định.
- **HTTP Response & Mã trạng thái quan trọng:**
  - **`200 OK`**: Thành công, nội dung nằm ở entity body.
  - **`301 Moved Permanently`**: Tài nguyên đã dời sang URL mới ở header `Location:`.
  - **`304 Not Modified`**: Dùng trong **Conditional GET** (bản cache còn mới, **không có body**).
  - **`400 Bad Request`**: Server không hiểu cú pháp yêu cầu.
  - **`404 Not Found`**: Không tìm thấy tài nguyên.
  - **`505 HTTP Version Not Supported`**: Không hỗ trợ phiên bản HTTP.

### 2.4. Cookies & Quyền riêng tư
Dù HTTP là *stateless*, web vẫn nhận diện giỏ hàng/đăng nhập nhờ **4 thành phần của Cookie**:
1. Header `Set-cookie: ID=1678` trong **HTTP response** từ server.
2. Header `Cookie: ID=1678` trong các **HTTP request** tiếp theo từ client.
3. Tệp cookie lưu cục bộ trên máy người dùng (do trình duyệt quản lý).
4. **Backend database** trên server lưu trạng thái gắn với ID đó.
- **First-party cookie:** Từ chính website bạn chủ động truy cập (ví dụ `nytimes.com`).
- **Third-party cookie (tracking cookie):** Từ bên thứ 3 nhúng quảng cáo (ví dụ `AdX.com`) dùng header `Referrer:` để theo dõi người dùng xuyên nhiều website. Theo **GDPR**, cookie định danh cá nhân được xem là *dữ liệu cá nhân* và cần người dùng đồng ý rõ ràng.

### 2.5. Web Cache (Proxy Server), Bài toán hiệu năng & Conditional GET
- **Proxy Server** vừa là *server* đối với client nội bộ, vừa là *client* đối với origin server.
- **Conditional GET:** Client gửi `If-modified-since: <date>`. Nếu chưa sửa đổi, server trả **`304 Not Modified` (body rỗng)** tiết kiệm băng thông và độ trễ.
- **Bài tập mẫu định lượng Web Cache (từ slide 45–48):**
  - *Thông số:* Access link = $1.54\text{ Mbps}$, LAN = $1\text{ Gbps}$, Internet RTT = $2\text{ s}$, kích thước object = $100\text{ Kbits}$, tần suất yêu cầu = $15\text{ req/s}$ → lưu lượng trung bình = $15 \times 100\text{ Kbits} = 1.50\text{ Mbps}$.
  - *Không có Cache:* $\rho_{\text{access}} = \frac{1.50}{1.54} \approx 0.97$ → trễ hàng đợi tăng vọt thành **hàng phút** (*minutes*)!
  - *Phương án 1 (nâng link lên 154 Mbps):* $\rho_{\text{access}} = 0.0097$, trễ ≈ $2\text{ s} + \text{ms}$, nhưng **rất đắt**.
  - *Phương án 2 (lắp Web Cache cục bộ, tỉ lệ trúng cache **hit rate = 0.4**):*
    - Lưu lượng đi qua access link giảm còn $0.6 \times 1.50 = 0.9\text{ Mbps}$ → $\rho_{\text{access}} = \frac{0.9}{1.54} \approx \mathbf{0.58}$ (trễ hàng đợi chỉ vài ms).
    - Độ trễ đầu-cuối trung bình:
      $$d_{\text{avg}} = 0.6 \times (2.01\text{ s}) + 0.4 \times (\text{vài ms}) \approx \mathbf{1.2\text{ s}}$$
      → Nhanh hơn **cả** nâng đường truyền 154 Mbps với chi phí rẻ hơn nhiều!

### 2.6. Tiến hóa HTTP/1.1 → HTTP/2 → HTTP/3 & QUIC

| Tiêu chí | HTTP/1.1 | HTTP/2 (RFC 7540) | HTTP/3 |
| :--- | :--- | :--- | :--- |
| **Định dạng** | Văn bản (Text-based) | Nhị phân (Binary), nén header **HPACK** | Nhị phân (Binary), nén header **QPACK** |
| **Giao vận** | TCP (1 kết nối tuần tự / nhiều TCP) | **1 kết nối TCP** duy nhất | **QUIC trên nền UDP** |
| **HOL Blocking** | Bị chặn nặng (FCFS theo response) | Giảm HOL ở tầng ứng dụng (chia **frame** xen kẽ + độ ưu tiên + server push), **nhưng vẫn bị HOL khi TCP mất gói** | **Khắc phục triệt để** nhờ kiểm soát lỗi/tắc nghẽn theo từng luồng (*per-object*) |
| **Thiết lập kết nối** | TCP handshake (+ TLS handshake) | 2 bắt tay nối tiếp (TCP + TLS) | **1 RTT** (kết hợp TCP+TLS) hoặc **0 RTT** (tái dùng *TLS session ticket*) |

## 3. Giao thức Truyền tệp FTP (*File Transfer Protocol*)

- Dùng **TCP** để truyền tệp tin tin cậy. Đặc trưng độc đáo là **kênh điều khiển *Out-of-band*** tách riêng 2 kết nối TCP:
  - **Cổng 21 (*Control connection*):** Giữ mở suốt phiên để gửi lệnh (`USER`, `PASS`, `LIST`, `RETR`, `STOR`).
  - **Cổng 20 (*Data connection*):** Chỉ mở tạm thời mỗi khi truyền 1 file xong rồi đóng.
- Khác với HTTP, FTP là giao thức **có trạng thái (*stateful*)** — server phải nhớ thư mục hiện tại và tài khoản đã đăng nhập.

| Tiêu chí | HTTP | FTP |
| :--- | :--- | :--- |
| **Kênh điều khiển** | **In-band** (lệnh & dữ liệu chung 1 kết nối) | **Out-of-band** (21 cho lệnh, 20 cho dữ liệu) |
| **Trạng thái** | **Stateless** (dùng Cookie nếu cần) | **Stateful** |
| **Mô hình dữ liệu** | Chủ yếu Pull | Cả Push & Pull |

## 4. Dịch vụ Thư điện tử (SMTP, POP3, IMAP & Webmail)

### 4.1. Ba thành phần chính & Giao thức SMTP (RFC 5321)
- 3 thành phần: **User Agent** (Outlook, Gmail app), **Mail Server** (chứa *Message Queue* cho thư đi & *User Mailbox* cho thư đến), và giao thức **SMTP**.
- **SMTP** chạy trên **TCP cổng 25** (hoặc 587 khi gửi từ client có xác thực):
  - Mô hình **Client PUSH** (đẩy thư đi).
  - Dùng **kết nối bền vững (*persistent connection*)**, kết thúc nội dung bằng dòng chỉ có dấu chấm `CRLF.CRLF`.
  - Di sản lịch sử: Header và body bắt buộc mã hóa dạng **7-bit ASCII**.
  - Các lệnh chính: `HELO`, `MAIL FROM:`, `RCPT TO:`, `DATA`, `QUIT`.

> **Phân biệt dễ nhầm:** **RFC 5321** định nghĩa *giao thức SMTP* (`MAIL FROM:`, `RCPT TO:`), còn **RFC 2822** định nghĩa *định dạng nội dung thư* (`From:`, `To:`, `Subject:` nằm bên trong body của lệnh `DATA`).

### 4.2. So sánh SMTP vs. POP3 / IMAP / HTTP

| Tiêu chí | SMTP | POP3 | IMAP | HTTP (Webmail) |
| :--- | :--- | :--- | :--- | :--- |
| **Vai trò** | Gửi/chuyển thư (Push) | Tải thư về máy (Pull) | Đọc & đồng bộ thư trên server (Pull) | Giao diện Web gửi/đọc thư |
| **Cổng mặc định** | TCP **25** (hoặc 587) | TCP **110** | TCP **143** (993 IMAPS) | TCP **80 / 443** |
| **Quản lý thư mục** | Không | Không (thường tải về xóa trên server) | **Có** (tạo folder, đồng bộ đã đọc giữa nhiều thiết bị) | Có |

> **Lưu ý Giảng viên BK — Chuỗi giao thức thực tế:** Sinh viên A gửi mail bằng **trình duyệt Web (Gmail)** đến sinh viên B đọc mail bằng **Outlook (POP3/IMAP)**:
> `Trình duyệt A` $\xrightarrow{\text{HTTP/HTTPS}}$ `Mail Server A` $\xrightarrow{\text{SMTP}}$ `Mail Server B` $\xrightarrow{\text{POP3 / IMAP}}$ `Outlook B`.
> (Lưu ý: Tầng Transport xuyên suốt đều là **TCP**!)

## 5. Hệ thống Tên miền — DNS (*Domain Name System*)

### 5.1. Vai trò & 4 dịch vụ chính của DNS
DNS vừa là **CSDL phân tán phân cấp**, vừa là **giao thức tầng ứng dụng** (thường chạy trên **UDP cổng 53**; dùng TCP khi chuyển vùng/bản tin lớn).
4 dịch vụ chính:
1. Dịch **tên miền → IP** (*hostname-to-IP translation*).
2. Bí danh máy chủ (*Host aliasing* — `CNAME`).
3. Bí danh máy chủ thư (*Mail server aliasing* — `MX`).
4. Phân tải (*Load distribution* — nhiều IP cho 1 tên miền).

**Tại sao không dùng 1 DNS Server trung tâm?** Tránh *Single point of failure*, nghẽn lưu lượng khổng lồ (Akamai xử lý ~2.2 nghìn tỷ truy vấn/ngày), trễ địa lý lớn và khó bảo trì → **không mở rộng được (*doesn't scale*)**.

### 5.2. Phân cấp DNS, Truy vấn Lặp vs. Đệ quy & Caching
- **Cấu trúc phân cấp:**
  1. **Root DNS Servers:** 13 cụm server logic toàn cầu (quản lý bởi **ICANN**), nhân bản vật lý khắp nơi.
  2. **TLD (*Top-Level Domain*) Servers:** Quản lý `.com`, `.org`, `.edu`, `.vn`...
  3. **Authoritative DNS Servers:** Lưu bản ghi chính thức của từng tổ chức (ví dụ `dns.hcmut.edu.vn`).
  4. **Local DNS Server:** Đóng vai trò **proxy** đứng ngoài phân cấp chuẩn, đi hỏi hộ client nội bộ và **cache** kết quả.
- **Hai kiểu truy vấn:**
  - **Đệ quy (*Recursive Query*):** Server được hỏi phải tự đi hỏi tiếp cho đến khi có kết quả rồi trả ngược lại → đặt gánh nặng lớn lên Root/TLD.
  - **Lặp (*Iterative Query* — chuẩn thực tế):** Local DNS lần lượt hỏi Root (nhận địa chỉ TLD) → hỏi TLD (nhận địa chỉ Authoritative) → hỏi Authoritative (nhận IP đích).
- **DNS Caching:** Bản ghi lưu tạm kèm thời gian sống **TTL (*Time-To-Live*)**. Nhờ cache, đa số truy vấn được trả lời ngay tại Local DNS (bỏ qua Root Server), nhưng dữ liệu có thể tạm lỗi thời nếu IP vừa đổi (*best-effort*).

### 5.3. Bản ghi tài nguyên DNS — Resource Records `(Name, Value, Type, TTL)`

| Type | `Name` | `Value` | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| **`A`** | Hostname | Địa chỉ IPv4 | Ánh xạ trực tiếp tên máy → IP |
| **`NS`** | Domain | Hostname của Authoritative DNS | Chỉ định máy chủ DNS quản lý miền |
| **`CNAME`** | Tên bí danh (*Alias*) | Tên chính thức (*Canonical name*) | Ví dụ: `www.hcmut.edu.vn` → `web01.hcmut.edu.vn` |
| **`MX`** | Domain | Hostname của Mail Server | Định tuyến email cho tên miền |

- **Cách Email phối hợp với DNS:** Server gửi mail truy vấn **`MX`** của miền nhận (VD `hcmut.edu.vn`) để biết tên mail server (`mail.hcmut.edu.vn`), sau đó truy vấn **`A`** (nếu chưa kèm trong mục *Additional Info*) để lấy IP thật rồi mới mở TCP cổng 25 gửi SMTP.
- **Bảo mật DNS:** Chống giả mạo/đầu độc cache (*DNS cache poisoning*) bằng **DNSSEC (RFC 4033)**.

## 6. Ứng dụng P2P (BitTorrent), Video Streaming (DASH & CDN)

### 6.1. So sánh thời gian phân bố file: Client-Server vs. P2P
Với $F$: kích thước file (bits), $N$: số peers, $u_s$: tốc độ upload của server, $u_i$: tốc độ upload của peer $i$, $d_{\min} = \min(d_i)$: tốc độ download chậm nhất:
$$D_{cs} \ge \max\left\{\frac{N \cdot F}{u_s},\; \frac{F}{d_{\min}}\right\}$$
$$D_{P2P} \ge \max\left\{\frac{F}{u_s},\; \frac{F}{d_{\min}},\; \frac{N \cdot F}{u_s + \sum_{i=1}^{N} u_i}\right\}$$
- **Nhận xét:** Trong Client-Server, $D_{cs}$ **tăng tuyến tính** theo $N$. Trong P2P, mỗi peer mới mang thêm upload $u_i$ ở mẫu số nên $D_{P2P}$ tiến tới **bão hòa** (*self-scalability*).

### 6.2. Giao thức BitTorrent
- **Torrent:** Nhóm peers cùng chia sẻ 1 file; file chia thành các **chunks** (thường **256 KB**); **Tracker** giữ danh sách IP của các peers (**không** chứa dữ liệu file).
- **Chọn chunk tải (*Rarest First*):** Ưu tiên yêu cầu chunk có **ít bản sao nhất** trong các neighbors để tránh thiếu hụt cục bộ.
- **Chọn peer gửi (*Tit-for-Tat*):** Mỗi **10 giây**, mở luồng gửi (**unchoke**) cho **Top 4 neighbors** gửi dữ liệu cho mình nhanh nhất; các peer khác bị chặn (**choke**).
- **Optimistic Unchoking:** Mỗi **30 giây**, chọn ngẫu nhiên 1 peer bị choke để gửi mồi — giúp người mới bắt đầu có chunk để trao đổi (nhưng cũng là kẽ hở cho *free-rider* tải chậm hoặc *Sybil attack*).

### 6.3. Video Streaming, DASH & CDN
- **Nén video:** *Spatial coding* (trong cùng khung hình) & *Temporal coding* (giữa các khung hình). **CBR** (tốc độ cố định) vs. **VBR** (thay đổi theo độ phức tạp cảnh quay).
- **Client-side Buffering:** Hấp thụ **Jitter** (biến thiên độ trễ ngắn hạn). *Lưu ý:* Nếu băng thông tụt xuống **thấp hơn bitrate video kéo dài**, buffer sẽ cạn (*underrun*) và đứng hình trừ khi hạ chất lượng.
- **DASH (*Dynamic Adaptive Streaming over HTTP*):** Chia video thành các chunks ngắn, mỗi chunk mã hóa ở **nhiều mức bitrate**, liệt kê trong **Manifest file**. Client tự quyết định **When** (khi nào tải), **What** (bitrate nào phù hợp băng thông hiện tại), **Where** (tải từ URL/server nào).
- **CDN (*Content Distribution Network*):** Phân tán bản sao ra rìa mạng để tránh *Single point of failure* & tắc nghẽn tại Mega-Server.
  - **Enter Deep (Akamai):** Đặt cụm server sâu trong mạng Access ISP — rất gần người dùng, khó quản lý số lượng lớn.
  - **Bring Home (Limelight):** Đặt cụm lớn tại **IXP** — dễ bảo trì hơn, xa hơn chút so với Enter Deep.
  - **Case Study:** **Netflix (OpenConnect)** dùng *Push Caching* giờ thấp điểm & client tự điều hướng; **YouTube** dùng *Pull Caching* & *DNS Redirect*.

## 7. Lập trình Socket (TCP vs. UDP trong Python)

| Tiêu chí | UDP (`SOCK_DGRAM`) | TCP (`SOCK_STREAM`) |
| :--- | :--- | :--- |
| **Thiết lập kết nối** | Không có bắt tay (*no handshake*) | **Bắt tay 3 bước** (*3-way handshake*) |
| **Đơn vị dữ liệu** | **Datagram** rời rạc (gửi kèm `(IP, port)` mỗi gói) | **Byte-stream** liên tục qua đường ống |
| **Độ tin cậy** | Không đảm bảo, có thể mất/đảo thứ tự | Đảm bảo đủ và đúng thứ tự |
| **Số Socket trên Server** | **1 socket duy nhất** phục vụ mọi client | **1 Welcoming Socket** + **$N$ Connection Sockets** (tổng **$N + 1$** socket cho $N$ kết nối đồng thời!) |

- **UDP Client/Server (Python):**
  ```python
  # Client
  s = socket(AF_INET, SOCK_DGRAM)
  s.sendto(msg.encode(), (serverName, serverPort))
  data, serverAddr = s.recvfrom(2048)

  # Server
  s = socket(AF_INET, SOCK_DGRAM)
  s.bind(('', serverPort))
  data, clientAddr = s.recvfrom(2048)
  s.sendto(reply.encode(), clientAddr)
  ```
- **TCP Client/Server (Python):**
  ```python
  # Client
  s = socket(AF_INET, SOCK_STREAM)
  s.connect((serverName, serverPort))
  s.send(msg.encode())
  reply = s.recv(1024)

  # Server
  welcome = socket(AF_INET, SOCK_STREAM)
  welcome.bind(('', serverPort))
  welcome.listen(1)
  conn, addr = welcome.accept() # Tạo Connection Socket riêng cho từng client
  data = conn.recv(1024).decode()
  conn.send(reply.encode())
  conn.close()
  ```
- **Xử lý Timeout:** Đặt timeout và bắt ngoại lệ `TimeoutError` khi gọi `recv()` để tránh chương trình bị treo vô hạn khi mất gói/rớt mạng.
- **Multi-threading trên Server:** Dùng đa luồng để server phục vụ **đồng thời nhiều client** mà không bị nghẽn (blocking) ở 1 client đang chờ dữ liệu.

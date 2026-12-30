# Chương 8: Siêu Tổng Hợp Lý Thuyết & Khái Niệm Đề Thi HCMUT

> **Nguồn trích xuất:** CHỈ tổng hợp từ **256 câu đề thi cuối kỳ CO3093 – HCMUT** có trong ngân hàng câu hỏi, **ưu tiên theo thứ tự mới nhất**: `[2231]` (HK2 22–23) → `[2121]` (HK2 21–22) → `[1921]` (EN 19–20) → `[0132]` / `[0132v2]` (HK2 18–19) → `[0001]` (CK 2009).
>
> **Cách đọc ký hiệu:**
> - 🔥 = Khái niệm/dạng câu xuất hiện trực tiếp trong **2 đề gần nhất (`[2231]` hoặc `[2121]`)** → ưu tiên học thuộc đầu tiên!
> - **Mục tiêu:** Không chỉ nêu đáp án đúng, mà **giải thích luôn các khái niệm liên quan trong phương án nhiễu** để nếu đề đổi góc hỏi vẫn khoanh chuẩn.
> - **Lưu ý tỷ lệ lặp:** Riêng `[2231]` và `[2121]` đã lặp lại **22/60 câu (~37% đề)** → nắm chắc chương này là nắm chắc khung điểm cao cuối kỳ.

---

## 1. Tầng Tổng quan, Độ trễ, Thông lượng & Kiến trúc Phân tầng (Ch.1)

### 1.1. 🔥 Độ trễ (*Delay*), Băng thông (*Bandwidth*) & Thông lượng (*Throughput*) `[2231] [2121] [0132]`
- **Gói cước ISP (ví dụ `100 Mbps`)** `[2231]`: Mô tả **tốc độ truyền dữ liệu (*transmission rate / bandwidth*)**, KHÔNG phải tốc độ lan truyền tín hiệu vật lý trong dây (*propagation speed*, thường $s \approx 2\times 10^8 \text{ đến } 3\times 10^8\text{ m/s}$).
- **4 thành phần độ trễ trên mỗi chặng (nodal delay):**
  $$d_{\text{nodal}} = d_{\text{proc}} + d_{\text{queue}} + d_{\text{trans}} + d_{\text{prop}}$$
  - **$d_{\text{trans}} = L/R$ (*Transmission delay*):** Thời gian **đẩy toàn bộ gói tin** dài $L$ bit lên đường truyền tốc độ $R$ bps. Phụ thuộc **độ dài gói $L$** và băng thông $R$ `[2231]`.
  - **$d_{\text{prop}} = d/s$ (*Propagation delay*):** Thời gian **1 bit lan truyền** dọc chiều dài dây $d$ với tốc độ $s$. Phụ thuộc khoảng cách vật lý và môi trường dẫn, **không phụ thuộc $L$** `[2231]`.
  - **$d_{\text{queue}}$ (*Queueing delay*):** Thời gian chờ trong hàng đợi router — phụ thuộc **cường độ lưu lượng (*traffic intensity*) $La/R$** ($a$: tốc độ gói đến trung bình). Khi $La/R \to 1$, độ trễ hàng đợi tăng vọt; khi $La/R > 1$, mất gói (*packet loss*).
  - **$d_{\text{proc}}$ (*Processing delay*):** Thời gian kiểm tra lỗi bit, đọc header IP và tra bảng định tuyến.
- **Store-and-Forward (*Lưu và chuyển tiếp*)** `[2121] [0132v2]`: Router/Switch phải nhận **đủ toàn bộ gói tin $L$** rồi mới bắt đầu gửi sang chặng tiếp theo.
  - Qua $N$ liên kết giống nhau tốc độ $R$: tổng $d_{\text{trans}} = N \cdot \frac{L}{R}$ (ví dụ 2 router = **3 chặng** → $\frac{3L}{R}$ `[2121]`).
  - Qua các liên kết khác tốc độ $R_1, R_2, \dots, R_k$: tổng $d_{\text{trans}} = \frac{L}{R_1} + \frac{L}{R_2} + \dots + \frac{L}{R_k}$ (ví dụ $R, 3R, R \Rightarrow \frac{7L}{3R}$ `[0132]`).
- **Thông lượng (*Throughput*)** `[0132v2]`: Tốc độ truyền file thực tế bị giới hạn bởi **nút cổ chai (*bottleneck link*)**:
  $$\text{Throughput} = \min(R_1, R_2, \dots, R_k) \quad \Rightarrow \quad t = \frac{\text{File size (bits)}}{\min(R_i)}$$
- **Ứng dụng thời gian thực (Video conferencing / VoIP):** Nhạy cảm nhất với **độ trễ (*delay*)** `[0132v2]` (thà mất vài khung/bit còn hơn trễ cao).

### 1.2. 🔥 Giao thức (*Protocol*), Biên mạng (*Edge*), Lõi mạng (*Core*) & Chuyển mạch `[2231] [2121] [0132]`
- **Giao thức (*Protocol*)** `[2231] [2121]`: Quy định đủ 3 yếu tố: **(1) định dạng gói tin**, **(2) thứ tự trao đổi gói tin**, và **(3) hành động thực hiện khi gửi/nhận gói tin**.
- **Biên mạng (*Network Edge*) vs. Lõi mạng (*Network Core*)** `[2231] [0132]`:
  - **Edge:** Các thiết bị đầu cuối (*end systems / hosts*: PC, laptop, smartphone, server) chạy ứng dụng mạng.
  - **Core:** Mạng lưới các **router / switch** liên kết để chuyển tiếp gói tin giữa các mạng khác nhau.
  - **Thiết bị chuyển tiếp liên mạng:** **Router** chuyển tiếp gói giữa **các mạng khác nhau** (xử lý IP); **Switch** chuyển tiếp trong **cùng LAN** (xử lý MAC); **Name server (DNS)** chỉ phân giải tên miền `[2231]`.
- **Chuyển mạch gói (*Packet Switching*) vs. Chuyển mạch kênh (*Circuit Switching*)** `[2231] [0132]`:
  - **Packet Switching:** Chia sẻ tài nguyên theo nhu cầu (*statistical multiplexing*) → **hiệu suất sử dụng tài nguyên mạng cao** hơn nhưng độ trễ thay đổi, có thể mất gói; **không** đảm bảo băng thông cố định.
  - **Circuit Switching:** Dành trước kênh cố định suốt phiên → đảm bảo băng thông và độ trễ ổn định, nhưng lãng phí khi thiết bị rỗi. Gồm **FDM** (chia theo tần số — cần bộ lọc tương tự phức tạp) và **TDM** (chia theo khe thời gian *time slot* — phần cứng số đơn giản hơn FDM `[0132v2]`).
  - **Tốc độ 1 mạch TDM:** $R_{\text{circuit}} = \text{số khung/giây} \times \text{bit/slot}$. Với $N$ slot trên đường truyền $R$, mỗi mạch có tốc độ $R/N$.
  - **Xác suất nhị thức (Packet Switching nhiều user)** `[2231] [0132]`: Với $n$ thiết bị độc lập, xác suất hoạt động mỗi máy là $p$, xác suất có đúng $k$ máy cùng gửi: $P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$. Xác suất *không vượt quá $m$ máy* $= \sum_{k=0}^{m} P(X=k)$.
- **Phạm vi mạng** `[2231]`: **LAN** (phòng, tòa nhà, trường học, công ty), **MAN** (đô thị/thành phố), **WAN** (liên tỉnh/quốc gia/toàn cầu).
- **Hệ phân tán (*Distributed System*):** Tập hợp nhiều máy tính độc lập kết nối nhưng hiển thị với người dùng như **một hệ thống nhất quán duy nhất**.

### 1.3. 🔥 Mô hình OSI (7 tầng) vs. TCP/IP (5 tầng) & Đóng gói (*Encapsulation*) `[2231] [2121] [0132]`
- **Lợi ích phân tầng (*layering*)** `[2121]`: Cấu trúc hệ thống rõ ràng, **mô-đun hóa**, dễ thay đổi/bảo trì từng tầng độc lập mà không phá vỡ toàn hệ thống.
- **Quan hệ giữa tầng `(N)` và `(N+1)`** `[2231]`: Tầng `(N)` **cung cấp dịch vụ cho tầng `(N+1)`**; tầng `(N)` **thêm header** vào dữ liệu nhận từ tầng `(N+1)`.
- **Đóng gói (*Encapsulation*)** `[2231] [2121]`: Khi đi từ **tầng cao xuống tầng thấp**, mỗi tầng bọc thêm **header** mới vào trước dữ liệu (*message → segment → datagram → frame → bits*); đi chiều ngược lại (*decapsulation*) thì bóc dần header.
  - Tổng kích thước truyền = `Payload` + tổng các header tầng dưới (ví dụ: message `200 B` + Transport `20 B` + Network `20 B` + Link `20 B` = **`260 bytes`** `[0132]`).

| Tầng | Tên tầng (TCP/IP 5 tầng) | PDU (Đơn vị dữ liệu) | Chức năng / Thiết bị chính |
| :---: | :--- | :--- | :--- |
| 5 | **Application** | Message | Giao tiếp ứng dụng: HTTP, DNS, SMTP, FTP, POP3, IMAP |
| 4 | **Transport** | Segment / Datagram | Truyền dữ liệu giữa **2 tiến trình** (port): TCP, UDP |
| 3 | **Network** | Datagram / Packet | Định tuyến & chuyển tiếp giữa **2 host / mạng** (IP): IPv4/IPv6, ICMP, OSPF, BGP, **Router** |
| 2 | **Data Link** | Frame | Truyền khung qua **1 chặng liên kết** (MAC): Ethernet, Wi-Fi 802.11, ARP, **Switch/Bridge** |
| 1 | **Physical** | Bit | Tín hiệu vật lý trên dây/sóng: **Hub, Repeater** |

---

## 2. Tầng Ứng dụng: HTTP, DNS, Email, FTP, P2P & Socket (Ch.2)

### 2.1. 🔥 Kiến trúc Ứng dụng: Client-Server vs. P2P & Multi-Thread `[2231] [2121] [1921] [0132]`
- **Client-Server** `[2231] [2121]`: Có **server chạy thường trực (*always-on*)**, thường có **IP cố định** (có thể gom cụm data center chia tải); các **client** kết nối ngắt quãng, IP có thể thay đổi động, **không giao tiếp trực tiếp** với nhau. Ví dụ: HTTP, SMTP, DNS, FTP.
- **Peer-to-Peer (P2P)** `[2231] [2121] [0132v2]`: **Không bắt buộc server thường trực**; các *peer* có vai trò ngang hàng (mỗi peer vừa có `client process` vừa có `server process`) và tự mở rộng năng lực phục vụ khi có thêm peer mới. Ví dụ chuẩn trong đề: **BitTorrent** `[2231] [2121]`.
- **Multi-Thread (Đa luồng) trên Server** `[2231] [2121]`: Giúp **một máy chủ phục vụ đồng thời nhiều máy khách** (khác với bẫy "client được phục vụ bởi nhiều server").
- **Chọn UDP vs. TCP ở tầng Ứng dụng** `[2231] [1921]`:
  - **TCP** (tin cậy, hướng kết nối, không mất dữ liệu): Thanh toán điện tử, chia sẻ file, web HTTP, email SMTP, **DASH** (video streaming thích ứng chạy trên HTTP/TCP `[2231]`).
  - **UDP** (nhẹ, không bắt tay, trễ thấp, chấp nhận mất gói nhỏ): **Họp truyền hình trực tuyến / VoIP** `[2231] [1921]`.
  - **Tham số lập trình viên được chọn ở tầng vận chuyển** `[1921]`: Giao thức (TCP/UDP) và **kích thước bộ đệm tối đa (*maximum buffer size*)**.

### 2.2. 🔥 Web & HTTP (1.1, 2, Cookie, Proxy Cache, Port) `[2231] [2121] [1921] [0132]`
- **Port trong URL** `[2231] [2121]`: `http://www.hcmut.edu.vn:3000` hoặc `:8080` chỉ ra **cổng dịch vụ trên Web server** đang dùng port riêng (khác cổng mặc định IANA **`80`** của HTTP, **`443`** của HTTPS).
- **Persistent vs. Non-persistent HTTP** `[1921]`:
  - **Non-persistent:** Mỗi đối tượng mở 1 kết nối TCP riêng → tốn **2 RTT / đối tượng** (1 RTT mở TCP + 1 RTT gửi HTTP request/nhận response).
  - **Persistent (HTTP/1.1):** Giữ kết nối TCP dùng chung → sau khi đã mở kết nối, mỗi đối tượng chỉ tốn tối thiểu **1 RTT**.
- **🔥 HTTP/2 giải quyết Head-of-Line (HOL) Blocking của HTTP/1.1** `[2121]`: Trong HTTP/1.1, 1 đối tượng lớn làm nghẽn các đối tượng nhỏ đứng sau trên cùng kết nối TCP. **HTTP/2** chia thông điệp thành các **khung nhỏ (*frames*)** và **truyền xen kẽ (*interleaved*)** giữa các luồng (*streams*).
- **HTTP Cookie** `[1921] [0132]`: Mẩu dữ liệu nhỏ do website gửi về và **lưu trong trình duyệt người dùng** để tạo trạng thái trên giao thức HTTP vốn *stateless*.
  - **Có dùng cho:** Thông tin ủy quyền (*authorization*), giỏ hàng (*shopping cart*), trạng thái phiên đăng nhập (*session / web email*).
  - **KHÔNG dùng cho:** **Mã lỗi trả về từ server** (mã lỗi nằm ở *status line* của HTTP response: `200 OK`, `301`, `304`, `400`, `404`) `[0132]`.
- **Web Cache (Proxy Server)** `[1921]`: Có **không gian ổ đĩa riêng** lưu bản sao đối tượng gần người dùng, giảm thời gian phản hồi & lưu lượng đường truyền ngoài. Đóng vai trò **vừa là server** (với trình duyệt client) **vừa là client** (với origin Web server).

### 2.3. 🔥 DNS (*Domain Name System*) `[2231] [2121] [1921] [0132] [0001]`
- **🔥 Định dạng Resource Record (RR)** `[2231]`: **`(name, value, type, ttl)`** (nhớ đúng thứ tự này!).
  - **`ttl`** (*Time-To-Live*): thời gian sống bản ghi trong cache tính bằng **giây** (ví dụ `86400` giây = **1 ngày** `[0001]`).
- **4 loại bản ghi DNS hay hỏi** `[2121]`:
  - **`A`**: Ánh xạ `hostname → IPv4` (ví dụ `hcmut-server.hcmut.edu.vn → 172.28.2.2`).
  - **`NS`**: Chỉ định tên miền con → tên **authoritative name server** quản lý nó.
  - **`CNAME`**: Tên bí danh (*alias*) → tên chính thức (*canonical name*).
  - **`MX`**: Tên miền → tên **mail server**.
- **Quan hệ hostname ↔ IP ↔ name server** `[1921] [0001]`:
  - **Nhiều hostname** có thể trỏ về **1 IP**, VÀ **1 hostname** có thể trỏ về **nhiều IP** (để cân bằng tải — load balancing).
  - **1 name server** có thể phục vụ **nhiều tên miền** khác nhau.
- **Quy trình phân giải** `[1921] [0132]`:
  - Khi local DNS server không có bản ghi trong cache, nó truy vấn từ **Root server** → TLD server → Authoritative server.
  - Trong kết quả `nslookup`, dòng `Server:` / `Address:` ở đầu là **địa chỉ DNS server đang trả lời**, KHÔNG phải IP máy khách hay IP tên miền cần tra `[0132]`.
- **Giao thức tầng vận chuyển của DNS** `[0132]`: Dùng **cả UDP và TCP** (cổng **53** — UDP cho truy vấn thông thường nhanh; TCP cho *zone transfer* hoặc gói phản hồi lớn > 512 bytes).

### 2.4. Email (SMTP, POP3, IMAP, HTTP), FTP & Socket `[2121] [1921] [0132] [0001]`
- **Email:**
  - **SMTP** `[2121] [1921]`: Dùng **TCP** (port 25), là giao thức **ĐẨY (*push protocol*)** — bẫy hay ra: nói SMTP là *pull* là SAI! Yêu cầu dữ liệu ở định dạng **7-bit ASCII** (ảnh/video phải mã hóa về ASCII, ví dụ Base64).
  - Gửi email giữa 2 hệ thống khác nhau cần tối thiểu: **2 UA (*User Agent*) + 2 MTA (*Mail Transfer Agent* / mail server)** `[1921]`.
  - **Nhận email (kéo từ server về máy):** **POP3** (port 110, tải về thường xóa trên server, không đồng bộ thư mục), **IMAP** (port 143, giữ thư trên server, đồng bộ thư mục nhiều thiết bị). Nếu dùng **trình duyệt Web (Webmail)** thì giữa trình duyệt và mail server dùng **HTTP/HTTPS** `[0132]`.
- **FTP** `[0132]`: Đặc trưng bởi **2 kết nối TCP song song (out-of-band)**: **`Control connection`** (port **21**) gửi lệnh xác thực/điều khiển và **`Data connection`** (port **20**) truyền tệp.
- **Lập trình Socket** `[2121] [1921] [0132] [0001]`:
  - Để định danh 1 tiến trình đích trên host B cần cặp **`(IP đích, Port đích)`** `[0132]`. Client bắt buộc biết **IP và Port của Server** `[1921]`.
  - Java: **`DatagramSocket(9876)`** tạo **UDP socket** ở cổng `9876` `[2121]`; **`ServerSocket(7654)`** tạo welcoming socket **TCP** (nếu chỉ gọi `accept()` 1 lần rồi `close()` cả server socket thì chỉ phục vụ được **1 client** `[0001]`).

---

## 3. Tầng Vận chuyển: Mux/Demux, UDP, RDT/GBN/SR & TCP (Ch.3)

*(Chương chiếm tỷ trọng RẤT lớn trong đề mới nhất **`[2231]` — 18/60 câu = 30% đề!**)*

### 3.1. 🔥 Vai trò Tầng Vận chuyển & Dịch vụ Best-Effort `[2231] [2121] [1921]`
- **Chức năng chính** `[2231] [2121]`: Cung cấp kênh truyền logic giữa **2 tiến trình (*process-to-process*)** dựa vào **Port number** (trong khi tầng Mạng là *host-to-host* dựa vào IP; tầng Liên kết dùng MAC).
- **Tầng Vận chuyển CÓ THỂ cung cấp** `[2231]`: Truyền dữ liệu **đáng tin cậy (*reliable*)** trên nền tầng Mạng IP vốn không tin cậy (*best-effort*) nhờ **Timer gửi lại + ACK + Checksum + Số thứ tự**.
- **Tầng Vận chuyển KHÔNG hỗ trợ (trong TCP/IP)** `[2231]`: **Không đảm bảo băng thông tối thiểu (*bandwidth guarantee*)** và **không đảm bảo độ trễ tối đa (*delay guarantee*)** do bị giới hạn bởi dịch vụ *best-effort* của tầng IP bên dưới!

### 3.2. 🔥 Multiplexing & Demultiplexing (UDP vs. TCP) `[2231] [1921] [0132v2]`
- **UDP (Connectionless Demux)** `[2231] [0132]`: Định danh socket dựa trên **2-tuple: `(Dst IP, Dst Port)`**.
  - Vì không phân biệt `(Src IP, Src Port)`, **1 UDP socket có thể nhận dữ liệu từ nhiều UDP socket khác nhau** `[0132]`.
- **TCP (Connection-oriented Demux)** `[2231] [1921] [0132v2]`: Định danh socket dựa trên **4-tuple: `(Src IP, Src Port, Dst IP, Dst Port)`**.
  - Hai gói **khác IP nguồn HOẶC khác cổng nguồn** sẽ được chuyển đến **2 socket khác nhau** (dù cùng đích!) `[2231]`.
  - **Số socket trên TCP server** để phục vụ đồng thời $N$ client: **`N + 1`** (1 *welcoming socket* + $N$ *connection sockets*) `[0132v2]`.
  - Khi server trả lời client `[1921]`: **đảo ngược cặp IP/Port nguồn ↔ đích**.

### 3.3. 🔥 Giao thức UDP & Phân tích Header Hexa `[2231] [1921] [0132]`
- **Đặc điểm Connectionless** `[1921]`: Không bắt tay, không đánh số thứ tự, không có ACK, gói có thể đến sai thứ tự hoặc bị mất. *(Bẫy: nói "gói UDP không bao giờ bị trễ" là SAI!)*
- **IP Spoofing với UDP** `[0132]`: DNS server nhận truy vấn UDP có IP nguồn giả mạo thành `Y` (IP thật là `Z`) sẽ **gửi phản hồi về địa chỉ giả `Y`** (không phát hiện được giả mạo).
- **So sánh Header UDP vs. TCP** `[2231] [2121] [0132]`:
  - **UDP header cố định `8 bytes`**: `Src Port (2B)`, `Dst Port (2B)`, `Length (2B)`, `Checksum (2B)`.
  - **TCP header tối thiểu `20 bytes`** → cùng tổng kích thước segment, **payload UDP nhiều hơn TCP ít nhất `12 bytes`** (`20 − 8 = 12`) `[2231] [2121]`.
  - **3 trường có ở CẢ TCP lẫn UDP:** **`Source Port`, `Destination Port`, `Checksum`** `[0132]`. *(UDP không có `Seq`, `Ack`, `rwnd`, `flags`.)*
  - **Kích thước tối đa UDP** (trường `Length` 16-bit): $2^{16} - 1 = 65{,}535$ bytes (đề gốc hay ghi mốc `65536` bytes `[0132]`).
  - **Công thức từ IP header:** `UDP length = IP total length − IP header length` `[1921]`.
- **🔥 Đọc UDP header dạng Hexa** `[0132]` — ví dụ `CB84 000D 001C 001C`:
  - 2 byte đầu (`CB84₁₆`): Source Port = $12\times 4096 + 11\times 256 + 8\times 16 + 4 = \mathbf{52100}$.
  - 2 byte tiếp (`000D₁₆`): Destination Port = `13`.
  - 2 byte thứ 3 (`001C₁₆`): **Tổng kích thước UDP (header + data)** = $1\times 16 + 12 = \mathbf{28\text{ bytes}}$ (payload = `28 − 8 = 20 B`).
  - 2 byte cuối (`001C₁₆`): Checksum.

### 3.4. RDT, Go-Back-N (GBN) & Selective Repeat (SR) `[1921] [0132]`
- Trong 4 giao thức `UDP, TCP, IP, Ethernet`, chỉ **`TCP`** vừa **kiểm tra lỗi** vừa **gửi lại gói tin** `[0132]` (UDP/IP/Ethernet chỉ phát hiện lỗi).
- **Go-Back-N (GBN) vs. Selective Repeat (SR)** `[1921]`:
  - **GBN:** Khi timeout, gửi lại **tất cả các gói từ gói mất trở đi** trong cửa sổ; bên nhận chỉ dùng *cumulative ACK* và hủy gói đến sai thứ tự.
  - **SR:** Bên gửi chỉ gửi lại **duy nhất gói bị mất hoặc lỗi**; bên nhận có bộ đệm lưu gói đến trước và gửi ACK riêng lẻ.

### 3.5. 🔥 TCP: Handshake, Seq/Ack, Overhead, Flow Control & RTT `[2231] [2121] [1921] [0132]`
- **TCP là giao thức:** Hướng kết nối (*connection-oriented*), bắt tay 3 bước, coi dữ liệu là **luồng byte liên tục (*stream of bytes*)**, dùng **send/receive buffers** để bù chênh lệch tốc độ đọc/ghi `[1921]`.
- **🔥 Bắt tay 3 bước (*3-way Handshake*)** `[2231] [2121] [0132]`:
  1. Client → Server: **`SYN=1, ACK=0`** (gói đầu tiên `[2231]`).
  2. Server → Client: **`SYN=1, ACK=1`** (cờ `SYN` dùng cho thiết lập kết nối `[2231] [2121]`).
  3. Client → Server: **`ACK=1`** — **có thể kèm luôn dữ liệu ứng dụng** ngay trong gói thứ 3. *(Câu hỏi bẫy `[2231] [2121]`: tính từ lúc bắt đầu, sau ít nhất **`2` gói tin** trao đổi qua lại thì client có thể bắt đầu gửi dữ liệu ở gói thứ 3!)*
- **🔥 Số thứ tự (`SEQ`) & Xác nhận tích lũy (`Cumulative ACK`)** `[2231] [1921] [0132]`:
  - `SEQ` = số thứ tự của **byte dữ liệu đầu tiên** trong segment. Nếu 2 segment liên tiếp có `SEQ` là `90` và `110` → kích thước dữ liệu segment 1 = $110 - 90 = \mathbf{20\text{ bytes}}$ `[2231]`.
  - Gửi `SYNACK` với `Ack = 100` (hoặc gói dữ liệu `Ack = 2861`) nghĩa là: **đã nhận đủ mọi byte trước đó và đang mong đợi byte tiếp theo số `100`** (hoặc `2861`) `[2231] [2121]`.
  - **Đến sai thứ tự (*out-of-order*):** Nếu nhận đủ `0..126`, mất seg 1 (`SEQ=127, 80B`), nhận seg 2 (`SEQ=207, 40B`) → bên nhận vẫn gửi **`ACK = 127`** (byte liên tục đầu tiên còn thiếu!) `[0132v2]`.
- **Hiệu suất đóng gói (Overhead)** `[2231] [0132]`:
  - Payload `60 B` + TCP `20 B` + IP `20 B` = `100 B` → **phần dữ liệu thực = `60%`**, overhead = `40%` `[2231]`.
  - File `65.536 B` với `MSS = 512 B` → `128` segment; mỗi segment thêm `56 B` header → tổng gửi = $128 \times (512 + 56) = \mathbf{72{,}704\text{ bytes}}$ `[0132]`.
- **🔥 Ánh xạ trường TCP Header & Flow Control** `[2231] [2121] [1921] [0132]`:
  - **`Receive Window (rwnd)`**: Nằm trong **TCP header**, **thay đổi liên tục** theo không gian trống bộ đệm nhận → dùng cho **Kiểm soát luồng (*Flow Control*)** `[2231] [2121]` (tránh làm tràn bộ đệm bên nhận).
  - **`FIN` flag**: Đóng kết nối (KHÔNG phải congestion control).
  - **`CWR` flag (*Congestion Window Reduced*)**: Phục vụ kiểm soát tắc nghẽn (KHÔNG phải RDT).
- **Công thức RTT & TimeoutInterval** `[2231] [2121] [0132]`:
  $$\text{EstimatedRTT} = (1-\alpha)\cdot \text{EstimatedRTT} + \alpha \cdot \text{SampleRTT} \quad (\alpha = 0.125)$$
  $$\text{DevRTT} = (1-\beta)\cdot \text{DevRTT} + \beta \cdot |\text{SampleRTT} - \text{EstimatedRTT}| \quad (\beta = 0.25)$$
  $$\text{TimeoutInterval} = \text{EstimatedRTT} + 4\cdot \text{DevRTT}$$
  → `TimeoutInterval` luôn **lớn hơn RTT một biên an toàn `4×DevRTT`** `[2231] [2121]`.

### 3.6. 🔥 Kiểm soát Tắc nghẽn TCP (*Congestion Control*): Tahoe vs. Reno `[2231] [1921]`
- **Slow Start** `[1921]`: Khi `cwnd < ssthresh`, `cwnd` tăng **theo hàm mũ (*exponentially* — gấp đôi mỗi RTT)** (bắt đầu từ `1 MSS`).
- **Congestion Avoidance (AIMD):** Khi `cwnd >= ssthresh`, `cwnd` tăng **cộng tính (+1 MSS mỗi RTT)** (KHÔNG tăng mũ mãi mãi!).
- **🔥 TCP Tahoe vs. TCP Reno khi mất gói:**
  - **TCP Tahoe** `[2231]`: Khi có **bất kỳ bất thường nào** (dù *Timeout* hay *3 Duplicate ACKs*) → `ssthresh = cwnd/2`, **`cwnd = 1 MSS`** rồi quay lại Slow Start. *(Bẫy: nói Tahoe giảm một nửa `cwnd` là nhầm sang Reno với 3 dup ACK!)*
  - **TCP Reno:** Khi *Timeout* → `cwnd = 1 MSS`. Khi *3 Duplicate ACKs* → `ssthresh = cwnd/2`, `cwnd = ssthresh` (Fast Recovery — giảm một nửa).

---

## 4. Tầng Mạng: IPv4, Subnetting/CIDR, NAT, DHCP, ICMP, IPv6, VC & Định tuyến (Ch.4)

### 4.1. 🔥 Kiến trúc Router, OpenFlow, Lập lịch & Mô hình truyền `[2121] [0132v2]`
- **Mất gói & độ trễ trong Router** `[0132]`: Xảy ra khi **tốc độ gói đến đầu vào vượt quá tốc độ cổng ra** gây đầy hàng đợi bộ đệm (*buffer overflow*).
- **Số bảng chuyển tiếp & số lần đi qua link** `[0132v2]`: Đường đi `A – R1 – R2 – R3 – B` (3 router): đi qua **`3` bảng chuyển tiếp** của router; và **4 liên kết hai chiều** (nếu đề tính số chặng vật lý cả gửi+nhận theo hình vẽ `q_0224` là `8`).
- **Router vs. Switch** `[0132]`: **Switch** dùng **MAC đích**; **Router** dùng **IP đích**.
- **🔥 OpenFlow (SDN Data Plane)** `[2121]`: **3 trường IP header KHÔNG thể *match* trong OpenFlow:** **`TTL`**, **`datagram length`**, và **`header checksum`** (vì chúng thay đổi ở mỗi chặng hoặc không phục vụ phân loại luồng).
- **🔥 4 thuật toán lập lịch hàng đợi (*Scheduling*)** `[2121]`:
  - **FIFO / FCFS:** Gói đến trước ra trước (*order of arrival*).
  - **Priority:** Ưu tiên tuyệt đối hàng đợi mức cao.
  - **Round Robin (RR):** Luân phiên xoay vòng từng lớp không trọng số.
  - **WFQ (*Weighted Fair Queueing*):** Luân phiên có trọng số.
- **🔥 4 kiểu truyền địa chỉ** `[2121]`: **Unicast** (1 → 1), **Multicast** (1 → **nhóm xác định**), **Broadcast** (1 → tất cả trong LAN), **Anycast** (1 → node gần nhất trong nhóm).

### 4.2. 🔥 IPv4, Subnetting, CIDR, Longest Prefix Match & Route Aggregation `[2231] [2121] [1921] [0132] [0001]`
- **IPv4 hợp lệ** `[0132]`: Mỗi octet từ **`0` đến `255`** (`192.168.256.255` là không hợp lệ).
- **Lớp IP & Mask mặc định:** Lớp A (`1–126`, `/8`, `255.0.0.0`), Lớp B (`128–191`, `/16`, `255.255.0.0`), Lớp C (`192–223`, `/24`, `255.255.255.0`), Lớp D (`224–239`, Multicast), Lớp E (`240–255`, Dự phòng).
- **Công thức Subnetting:**
  - Số host khả dụng $= 2^h - 2$ ($h = 32 - \text{prefix}$). Lưu ý: **phải tính cả cổng router** khi đếm IP gán trong LAN (`192.168.192.10/29` → tối đa **6** thiết bị gồm cả router `[1921]`).
  - Tìm Network ID = `IP AND Subnet Mask` (đặt toàn bộ bit host = `0`); Broadcast ID = đặt toàn bộ bit host = `1`. *(Xem hướng dẫn giải nhị phân chi tiết tại **Chương 4, Mục 8**!)*
- **Đếm subnet theo "quy tắc hòn đảo"** `[2121] [0132v2]`: Cô lập các router → mỗi miền kết nối còn lại (mỗi LAN gắn router + **mỗi liên kết giữa 2 router**) là **1 subnet**. Tam giác 3 router + 3 LAN = **`6` subnets** `[2121]`.
- **🔥 Longest Prefix Matching (LPM)** `[2231] [2121] [0132] [0001]`: Đổi IP đích sang **nhị phân**, so khớp với mọi prefix trong bảng định tuyến và chọn dòng có **số bit khớp (prefix length) dài nhất**; nếu không khớp dòng nào → gửi ra **Default Route (`0.0.0.0/0`)**.
- **Route Aggregation / Supernetting** `[2121]`: Gộp các mạng liên tiếp bằng cách giữ **đoạn bit chung dài nhất (LCP)** (vd: 4 mạng `200.23.16.0/23`, `.18.0/23`, `.20.0/23`, `.22.0/23` → **`200.23.16.0/21`** hoặc supernet `/20` theo đề gốc).

### 4.3. 🔥 Phân mảnh IPv4 (*Fragmentation*), NAT, DHCP, ICMP & IPv6 `[2231] [2121] [1921] [0132] [0001]`
- **🔥 Phân mảnh IPv4 (IP header = 20B)** `[2231] [2121] [1921] [0132v2]`:
  - Payload tối đa mỗi mảnh = $\lfloor (\text{MTU} - 20)/8 \rfloor \times 8$ (phải chia hết cho `8`!).
  - **`Fragment Offset`** = `byte dữ liệu bắt đầu / 8` → dùng để **sắp xếp lại mảnh tại đích** `[1921]`.
  - **`MF` (*More Fragments*)**: `1` nếu còn mảnh sau, `0` ở mảnh cuối. **`TTL`** giảm `1` tại mỗi router (`TTL = 10` → đi qua tối đa **`10` router** `[1921]`).
  - Ví dụ nhanh: Datagram `3000 B` (payload `2980 B`), `MTU = 1500 B` → payload tối đa mỗi mảnh = `1480 B` → cần $\lceil 2980/1480 \rceil = \mathbf{3}$ mảnh `[2231] [2121]`.
- **🔥 NAT (*Network Address Translation*)** `[2231] [0001]`:
  - **Giải pháp tiết kiệm IP public nhất** cho công ty 250 máy dùng Private IP: đăng ký **1 IP public** làm gateway chạy **NAT/PAT** `[0001]`.
  - Router NAT duy trì **bảng ánh xạ**: `(WAN IP, WAN Port) ↔ (LAN IP, LAN Port)`. Chú ý đổi cả **IP lẫn Port** khi đi từ trong ra ngoài `[2231]`.
- **🔥 DHCP (*Dynamic Host Configuration Protocol*)** `[2231] [1921] [0132v2]`:
  - Quy trình 4 bước **D-O-R-A**: **`DHCP Discover` → `DHCP Offer` → `DHCP Request` → `DHCP ACK`** `[2231]` (chạy trên UDP port 67/68).
  - IP cấp phát **có thời hạn (*lease time*)**, không vĩnh viễn `[1921]`. Hỗ trợ 3 kiểu: **Dynamic, Automatic, Static (theo MAC)**.
- **🔥 ICMP (*Internet Control Message Protocol*)** `[2231] [2121] [1921] [0132v2]`:
  - Hoạt động ở **tầng Mạng (Network)** `[2231]`, đóng gói **bên trong gói IP** `[2231] [2121]` (KHÔNG nằm trong TCP/UDP!).
  - Chức năng: **Báo lỗi ở tầng Mạng** (ví dụ `Destination Unreachable`, `TTL Expired`) — giao thức IP thuần không tự báo lỗi `[1921]`.
  - **`ping`** dùng ICMP Echo Request/Reply (`Request timed out` = không nhận hồi đáp ICMP từ đích).
  - **`traceroute` / `tracert`** `[2231] [2121] [1921]`: Dò đường đi & độ trễ các router bằng cách kết hợp **UDP (hoặc ICMP Echo) + phản hồi ICMP (`TTL Expired`)**.
  - *Bẫy phân biệt trong câu nhiễu:* **ARP** (IP → MAC), **RARP** (MAC → IP, cũ).
- **🔥 IPv6 & Tunneling** `[2121] [1921] [0132]`:
  - Không gian địa chỉ: **$2^{128}$** địa chỉ `[2121]` (8 nhóm × 4 ký tự hex `0–9, a–f`; chỉ được phép dùng dấu **`::` tối đa 1 lần**).
  - Header IPv6 **cố định `40 bytes`**, ít trường hơn IPv4 (bẫy: nói "độ dài IPv6 header thay đổi giống IPv4" là **SAI** `[0132]`).
  - **IPv6 đã loại bỏ Broadcast** (chỉ còn Unicast, Multicast, Anycast) `[1921]`.
  - **Tunneling** `[1921]`: Bọc gói IPv6 bên trong gói IPv4 để đi qua đoạn mạng trung gian chỉ hỗ trợ IPv4.
- **Virtual Circuit (VC) vs. Datagram** `[0132] [0001]`:
  - 3 chức năng VC: **`call setup`, `forwarding`, `routing`** `[0132]`; 3 pha đúng thứ tự: **Setup → Data Transfer → Teardown**.
  - **Cách làm bảng chuyển tiếp VC (4 cột):** mỗi dòng là **`(In Intf, In VC#) → (Out Intf, Out VC#)`**. Khi gói tin đến, khớp cả `(In Intf, In VC#)`, **đổi nhãn** thành `Out VC#` rồi đẩy ra `Out Intf`.
  - **Quy tắc trùng/đổi nhãn:** 2 VC trên **cùng 1 đường truyền** bắt buộc **khác nhãn VC**; 2 VC **khác cổng vào** được trùng nhãn VC vào, nhưng khi gộp ra **cùng 1 cổng ra** phải đổi sang **2 nhãn VC ra khác nhau**. Chiều phản hồi ngược nhớ **đảo `(Vào ↔ Ra)`**. *(Xem quy trình 4 bước giải sơ đồ hình thoi tại **Chương 4, Mục 8.5**!)*
  - VC đảm bảo **QoS tốt hơn**, nhưng mọi router trên đường (kể cả router lõi) phải lưu trạng thái & kém chịu lỗi hơn Datagram khi router giữa hỏng `[0001]`.
  - Datagram chỉ định tuyến theo **IP đích** (không phân biệt IP/cổng nguồn như VC) nên không thể ép 2 luồng H1→H3 và H2→H3 đi 2 đường khác nhau ở Router A chỉ dựa vào đích H3 `[0132v2]`.

### 4.4. 🔥 Thuật toán & Giao thức Định tuyến: Dijkstra, DV, OSPF, RIP, BGP `[2231] [2121] [1921] [0132] [0001]`
- **Link State (LS) vs. Distance Vector (DV)** `[2231] [2121] [1921] [0132] [0001]`:
  - **Link State (Dijkstra):** Mọi router biết **toàn bộ topology mạng** (flooding LSA). Chạy **Dijkstra** tìm đường ngắn nhất từ 1 nút nguồn tới tất cả đích.
  - **Distance Vector (Bellman-Ford):** Router **chỉ trao đổi vector khoảng cách với router láng giềng trực tiếp**, cập nhật $D_x(y) = \min_v \{c(x,v) + D_v(y)\}$. Nhược điểm: vòng lặp ***count-to-infinity*** khi link đứt; khắc phục một phần bằng ***route poisoning*** (đặt metric = $\infty$) và ***split horizon***.
- **Nội miền (*Intra-AS*) vs. Liên miền (*Inter-AS*)** `[2231] [2121] [1921] [0132] [0001]`:
  - **OSPF** (Intra-AS): Dùng **Link State (Dijkstra)** `[2231] [2121]`; dùng **Hello protocol** khám phá láng giềng; nhận LSA trùng *sequence number* thì **bỏ qua (*ignore*)** `[1921]`.
  - **RIP** (Intra-AS): Dùng **Distance Vector**, chỉ gửi cho láng giềng trực tiếp; số hop tối đa hợp lệ = **`15`** (`16` = vô cực) `[0132]`.
  - **🔥 BGP (Inter-AS):** Định tuyến giữa các **AS (*Autonomous System*)** `[2231] [0132] [0001]`:
    - **`eBGP`**: Trao đổi thông tin tầm với giữa **2 AS khác nhau** (ví dụ `(AS2, AS1)` và `(AS2, AS3)` `[2231]`).
    - **`iBGP`**: Lan truyền thông tin học được từ eBGP tới các router **bên trong cùng AS** `[1921]`.
    - BGP **không nhất thiết trả về đường ngắn nhất** vì phụ thuộc **chính sách (*policy*)** của từng AS `[0001]`.
- **Default routing** `[1921]`: Nên dùng trên **stub network** (mạng chỉ có **1 lối ra duy nhất**).
- **Lệnh Cisco IOS & SNMP** `[1921] [0132]`:
  - OSPF dùng **wildcard mask** ngược với subnet mask (`network 172.28.1.0 0.0.0.255`); `show ip route` ký hiệu `O` = OSPF, `C` = Connected, `R` = RIP, `S` = Static.
  - **SNMP** quản lý tập đối tượng **MIB (*Management Information Base*)** `[1921]`.

---

## 5. Tầng Liên kết dữ liệu & Mạng LAN (Ch.5)

*(Tỷ trọng RẤT cao trong `[2121]` — 16/59 câu và `[2231]` — 9/60 câu!)*

### 5.1. 🔥 Dịch vụ Layer 2, Parity 2D & Duplex `[2121] [0132]`
- **Dịch vụ Layer 2** `[2121]`: Đóng khung (*Framing*), kiểm soát truy cập đường truyền (*Link access*), phát hiện/sửa lỗi (*Error detection/correction*).
- **Dịch vụ có ở CẢ tầng 2, tầng 3 và tầng 4** `[2121]`: **Phát hiện lỗi (*Error detection*)**.
- **Chế độ truyền** `[2121]`: **Half-duplex** (gửi/nhận 2 chiều nhưng **không đồng thời**); **Full-duplex** (đồng thời 2 chiều); **Simplex** (chỉ 1 chiều).
- **Mạng quảng bá (*broadcast link*)** `[2231]`: Tất cả node cùng truy nhập chung **1 đường truyền vật lý** (khác *point-to-point* nối từng cặp node).

### 5.2. 🔥 Đa truy cập (MAC), Slotted ALOHA, Token Passing & CSMA/CD `[2231] [2121] [1921] [0132]`
- **🔥 Slotted ALOHA vs. Token Passing** `[2231]`:
  - **Slotted ALOHA** (Random Access): **Phân tán hoàn toàn**, không cần nút điều phối; chia khe thời gian; vẫn có thể đụng độ; khi chỉ có 1 nút truyền thì chiếm trọn đường truyền $R$.
  - **Token Passing** (Taking Turns): Phải chờ thẻ bài (*token*) mới được truyền — không đụng độ nhưng có độ trễ xoay vòng/nguy cơ mất token.
- **🔥 Ethernet & CSMA/CD** `[2231] [2121] [1921] [0132]`:
  - Các giao thức đa truy cập chính: **CSMA/CD** (Ethernet có dây) và **CSMA/CA** (Wi-Fi không dây) `[1921]`. *(Token Ring, Bluetooth, ATM, MPLS không dùng CSMA/CD.)*
  - Khi phát hiện **đụng độ (*collision*)** `[2231] [2121]`: Node **ngừng truyền ngay** và chờ ngẫu nhiên theo **Binary Exponential Backoff** trước khi gửi lại (KHÔNG phải Switch hay Router lưu gửi lại!).
  - **Công thức tính nhanh Backoff `[0132] [0132v2]`:**
    - Sau lần đụng độ thứ $n$ (tối đa $m = \min(n, 10)$), chọn ngẫu nhiên $K \in \{0, 1, \dots, 2^m - 1\}$.
    - Xác suất chọn 1 giá trị $K$ cụ thể: **$P = \frac{1}{2^m}$** (ví dụ $n=4 \Rightarrow 1/16$; $n=5 \Rightarrow 1/32$).
    - Thời gian chờ: **$T = K \times 512 \text{ bit-times} = \frac{K \times 512}{R}$** (trên Ethernet `10 Mbps`, 512 bit-time $= 51.2\,\mu\text{s}$: $K=4 \Rightarrow 204.8\,\mu\text{s}$; $K=8 \Rightarrow 409.6\,\mu\text{s}$).
  - Tại sao vẫn đụng độ dù đã nghe kênh rỗi trong CSMA? Do **độ trễ lan truyền (*propagation delay*)**.

### 5.3. 🔥 Địa chỉ MAC, Khung Ethernet & Giao thức ARP `[2231] [2121] [1921] [0132]`
- **Địa chỉ MAC** `[0132]`: Dài **48 bit (6 bytes hex)** → không gian **$2^{48}$** địa chỉ. Trên Windows xem bằng lệnh **`ipconfig /all`** `[2121]` (Linux: `ifconfig` / `ip a`).
  - **Broadcast MAC:** `FF:FF:FF:FF:FF:FF`.
  - **Multicast MAC** `[0132]`: Bit thấp nhất (**LSB**) của **byte đầu tiên** bằng **`1`** (tức chữ số hex thứ 2 là **số lẻ**: `1, 3, 5, 7, 9, B, D, F` — ví dụ **`47`**`:20:1B:2E:08:EE` vì `7₁₆ = 0111₂`).
- **Cấu trúc Ethernet Frame (IEEE 802.3)** `[2231] [2121] [0132]`:
  - Gồm: `Preamble (8B)` | `Dst MAC (6B)` | `Src MAC (6B)` | `Type/Length (2B)` | `Payload (46–1500B)` | `CRC (4B)`.
  - **KHÔNG có trường `Sequence Number`** trong header Ethernet `[2231] [2121]`.
  - **Kích thước tối thiểu (chưa tính Preamble):** **`64 bytes`** (`6+6+2+46+4 = 64`) `[0132]`.
- **🔥 Giao thức ARP (*Address Resolution Protocol*)** `[2231] [2121]`:
  - Ánh xạ **`IP → MAC`** trong cùng mạng LAN (RARP làm ngược lại).
  - **ARP Request** gửi **Broadcast** (`FF:FF:...`) vì máy gửi **chưa biết MAC của đích**; **chỉ duy nhất máy có IP khớp** mới trả lời bằng **ARP Reply (Unicast)** `[2231] [2121]`.
  - **Số bảng ARP trên Router `R`** `[2121]`: Mỗi giao diện (subnet LAN) có 1 bảng ARP/ánh xạ riêng (2 mạng LAN nối Router `R` → **`2` bảng ARP**).
- **🔥 Quy tắc đổi MAC giữ IP qua Router** `[2121] [1921]`:
  - Khi Host A gửi gói tới Host B **khác LAN** (qua Router): **IP nguồn & IP đích giữ nguyên** xuyên suốt đường đi; **MAC nguồn & MAC đích đổi ở mỗi chặng** (trở thành MAC cổng ra của thiết bị gửi & MAC cổng vào của Router/máy nhận chặng kế tiếp).
  - Khi HTTPS Server nhận gói từ Host A qua Router A (`Fa0/0` hướng A, `Fa0/1` hướng Server): **MAC nguồn của frame** là MAC cổng **`Fa0/1`** của Router A `[1921]`.

### 5.4. 🔥 Switch Self-Learning, Collision/Broadcast Domain & VLAN 802.1Q `[2231] [2121] [0132]`
- **Switch (Tầng 2)** `[2231] [2121]`:
  - Tra bảng bằng **`Destination MAC address`** để chọn cổng ra; học cổng vào bằng **`Source MAC address`**.
  - Nếu MAC đích **chưa có** trong bảng → ***flooding*** (chuyển ra **mọi cổng trừ cổng vừa đi vào**) `[2231] [2121]`.
- **Collision Domain & Broadcast Domain:** *(Xem quy trình 3 bước & 15 câu luyện tại **Chương 5, Mục 7** và **Đề 5**!)*
  - **Hub / Repeater (Tầng 1):** **Không chia** CD, **không chia** BD (`88 máy, 10 Hub, 2 Repeater` → **1 CD, 1 BD**).
  - **Bridge / Switch (không VLAN):** **Chia CD theo từng cổng**, chung **1 BD** (dây uplink nối 2 Switch chỉ tính **1 CD**).
  - **Switch chia VLAN / Router (Tầng 3):** Router chia cả **CD** lẫn **BD** theo từng cổng.
- **VLAN (IEEE 802.1Q)** `[2121] [0132]`:
  - Số VLAN tối đa: **$2^{12} = 4096$** ID (thực tế dùng `1..4094`) `[0132v2]`.
  - Lệnh Cisco gán cổng vào VLAN: **`switchport access vlan X`** `[0132]`.
  - Các máy cùng VLAN 1 và cùng dải mạng (ví dụ `192.168.1.x/16` và `192.168.2.x/16`) ping thấy nhau trực tiếp qua Switch `[2121]`.

---

## 6. Mạng Không dây & Di động (Ch.6)

- **🔥 Các chuẩn IEEE cần phân biệt** `[2121]`:
  - **`IEEE 802.3`**: Ethernet (mạng LAN có dây).
  - **`IEEE 802.11`**: **Wi-Fi** (Wireless LAN).
  - **`IEEE 802.15`**: **Bluetooth** (WPAN tầm ngắn).
  - **`IEEE 802.16`**: WiMAX (WMAN).
- **🔥 Đặc tính kênh vô tuyến** `[2121]`: Tín hiệu suy giảm khi đi xa (*path loss*), phản xạ nhiều đường (*multipath*), chịu nhiễu nên **tốc độ truyền thay đổi theo khoảng cách và SNR** (bẫy: nói "tốc độ là hằng số không phụ thuộc khoảng cách" là **SAI**!).
- **Truy cập môi trường & Khung 802.11** `[0132]`:
  - Wi-Fi dùng **`CSMA/CA`** (*Collision Avoidance*) thay cho `CSMA/CD` (do khó tự nghe đụng độ khi đang phát và có vấn đề *hidden terminal*).
  - Khung dữ liệu IEEE 802.11 có tối đa **`4` trường địa chỉ MAC** (`Address 1..4`).

---

## 7. An ninh Mạng máy tính (Ch.7)

### 7.1. 🔥 Mã hóa Đối xứng (*Symmetric*) vs. Khóa Công khai (*Public-Key*) `[2231] [2121] [0132]`
| Tiêu chí | Mã hóa Đối xứng (*Symmetric*) | Mã hóa Khóa Công khai (*Public-Key / RSA*) |
| :--- | :--- | :--- |
| **Số khóa dùng khi mã/giải** | **Cùng 1 khóa `Ka`** cho cả mã hóa lẫn giải mã `[0132v2]` | Cặp 2 khóa khác nhau (`Public Key` & `Private Key`) |
| **Tổng khóa cho `N` người liên lạc từng cặp** | **$\dfrac{N(N-1)}{2}$** khóa `[0132]` | **`2N`** khóa (`N` cặp) `[0132]` |
| **🔥 Gửi thông điệp BÍ MẬT cho Alice** | Dùng khóa bí mật chung | Mã bằng **`Public key` của Alice** (chỉ Alice giải được bằng *Private key* của mình) `[2231] [2121]` |
| **🔥 Tạo CHỮ KÝ SỐ (*Digital Signature*)** | Không dùng | Ký bằng **`Private key` của người ký** (ai cũng kiểm chứng được bằng *Public key* của người ký) `[2231] [2121]` |

### 7.2. 🔥 Hàm băm, SSL/TLS, HTTPS, Firewall, WPA2 & Trojan `[2231] [2121] [0132]`
- **🔥 Hàm băm mật mã $h = H(x)$** `[2121]`: Đầu ra $h$ có **độ dài cố định**, tính chất **một chiều** (không thể suy ngược lại $x$ từ $h$), dùng để **kiểm chứng tính toàn vẹn thông điệp (*integrity*)**.
- **🔥 SSL/TLS & HTTPS** `[2121] [0132]`:
  - **HTTPS** = **HTTP chạy trên SSL/TLS**, dùng **`TCP port 443`** (khác HTTP `TCP 80` và bẫy `UDP 443` / `IPsec`).
  - **SSL/TLS dùng CẢ HAI loại mã hóa** `[0132]`: **Public-key** để xác thực & trao đổi khóa phiên, sau đó dùng **Symmetric-key** để mã hóa dữ liệu nhanh.
- **🔥 Tường lửa (*Firewall*)** `[2231] [2121]`: Mục tiêu chính là **bảo vệ mạng nội bộ trước các nguy cơ từ bên ngoài** bằng cách lọc gói theo luật (cho phép/chặn theo IP, port, giao thức — không chặn toàn bộ lưu lượng ra ngoài).
- **🔥 WPA2** `[2121]`: Chuẩn bảo mật dành cho **Wireless LAN (Wi-Fi)** (không phải Ethernet, Bluetooth hay mạng di động).
- **Trojan** `[0132]`: Mã độc **ẩn bên trong một phần mềm hữu ích**, chỉ lây khi **người dùng chủ động tải/cài đặt** (khác *Worm* tự lan truyền qua mạng không cần người dùng).

---

## 8. Bảng Tổng Hợp Công Thức, Số Cổng & Bẫy Hay Ra Nhất

### 8.1. Bảng số cổng (Port) & chuẩn giao thức cốt lõi
| Giao thức | Tầng Vận chuyển | Port mặc định | Ghi chú đề HCMUT |
| :--- | :---: | :---: | :--- |
| **HTTP** | TCP | `80` | URL `:3000` / `:8080` là port riêng server |
| **HTTPS (HTTP + SSL/TLS)** | TCP | `443` | Bẫy hay gặp: `UDP 443` là SAI |
| **DNS** | UDP & TCP | `53` | RR = `(name, value, type, ttl)` |
| **SMTP** | TCP | `25` | Push protocol, 7-bit ASCII |
| **POP3 / IMAP** | TCP | `110` / `143` | Pull protocol nhận email |
| **FTP** | TCP | `21` (Control) / `20` (Data) | 2 kết nối song song (*out-of-band*) |
| **DHCP** | UDP | `67` (Server) / `68` (Client) | D-O-R-A, IP có *lease time* |

### 8.2. Bảng công thức tính toán nhanh
| Đại lượng | Công thức | Ghi chú |
| :--- | :--- | :--- |
| **Transmission delay** | $d_{\text{trans}} = L/R$ | Phụ thuộc độ dài gói $L$ |
| **Propagation delay** | $d_{\text{prop}} = d/s$ | Phụ thuộc chiều dài dây $d$, không phụ thuộc $L$ |
| **Traffic intensity** | $I = La/R$ | $I \to 1$: trễ hàng đợi tăng vọt |
| **Throughput nút cổ chai** | $\min(R_1, R_2, \dots, R_k)$ | Đổi **Bytes × 8 = bits** trước khi chia! |
| **Store-and-Forward** | $\sum L/R_i$ | 2 router = 3 chặng liên kết |
| **Xác suất nhị thức** | $\binom{n}{k} p^k (1-p)^{n-k}$ | Dùng cho nhiều user chung gói |
| **UDP Length (từ IP)** | `IP total − IP header` | UDP header = `8 B`, TCP min = `20 B` |
| **EstimatedRTT / Timeout** | $(1-\alpha)E + \alpha S$ ; $E + 4\cdot\text{DevRTT}$ | $\alpha=0.125,\ \beta=0.25$ |
| **Host khả dụng / Subnet** | $2^{32-p} - 2$ | Nhớ tính cả cổng router nếu đề hỏi tổng thiết bị |
| **Phân mảnh IPv4** | $\text{payload}_{\max} = \lfloor(\text{MTU}-20)/8\rfloor\times 8$ | `Offset` = byte bắt đầu / 8 |
| **CSMA/CD Backoff** | $P = 1/2^m$ ; $T = K \times 512/R$ | $m = \min(n, 10)$; 10 Mbps → `51.2 µs`/slot |
| **Số khóa bảo mật ($N$ người)** | Đối xứng: $N(N-1)/2$ ; Công khai: $2N$ | Công khai mỗi người 1 cặp (2 khóa) |
| **Không gian địa chỉ** | MAC: $2^{48}$ ; VLAN: $2^{12}$ ; IPv6: $2^{128}$ | IPv4: $2^{32}$ |

### 8.3. Top 10 cặp khái niệm "dễ bị lừa" nhất đề HCMUT
1. **`Transmission delay` vs. `Propagation delay`:** chỉ $d_{\text{trans}}$ phụ thuộc kích thước gói $L$; gói cước ISP là $R$, không phải $s$.
2. **`TCP` đảm bảo tin cậy, KHÔNG đảm bảo băng thông/độ trễ** (giới hạn bởi IP *best-effort*).
3. **`TCP Tahoe` vs. `TCP Reno`:** Tahoe luôn hạ `cwnd = 1 MSS` với mọi sự cố mất gói.
4. **`UDP demux` (2-tuple: đích) vs. `TCP demux` (4-tuple: nguồn + đích)** — server TCP cần `N + 1` socket.
5. **`SMTP` (Push, gửi) vs. `POP3/IMAP` (Pull, nhận) vs. `HTTP` (Webmail)**.
6. **`OSPF` (Link State/Dijkstra, Intra-AS) vs. `RIP` (DV, max 15 hop) vs. `eBGP` (Inter-AS) vs. `iBGP` (nội AS)**.
7. **`IP` giữ nguyên, `MAC` đổi qua từng chặng Router** (tại server đích, Src MAC là cổng ra của Router cuối).
8. **`ICMP` nằm TRONG gói `IP` (Layer 3)** — không phải TCP/UDP; `traceroute` dùng UDP + ICMP.
9. **`OpenFlow` không match `TTL`, `datagram length`, `header checksum`**.
10. **Mã hóa bí mật = `Public key` người nhận · Chữ ký số = `Private key` người ký**.

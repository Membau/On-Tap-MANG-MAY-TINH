# Chương 1: Tổng quan về Mạng máy tính & Internet

> Giáo trình ôn tập chi tiết theo toàn bộ 51 slide học phần **CO3093 - Mạng máy tính** (Khoa Khoa học & Kỹ thuật Máy tính, ĐH Bách Khoa — ĐHQG-HCM).

## 1. Internet là gì và Giao thức (Protocol)

### 1.1. Hai góc nhìn về Internet
Mạng Internet có thể được hiểu theo hai góc độ bổ sung cho nhau:

1. **Góc nhìn Hạ tầng (*Nuts and Bolts*):**
   - **Thiết bị đầu cuối (*Hosts / End systems*):** Hàng tỷ thiết bị tính toán chạy các ứng dụng mạng nằm tại rìa mạng (*network edge*), bao gồm laptop, PC, smartphone, máy chủ (server) và cả thiết bị IoT.
   - **Đường truyền (*Communication links*):** Cáp đồng, cáp quang, sóng vô tuyến (Wi-Fi, 4G/5G). Thông số đặc trưng là **băng thông (*bandwidth* / tốc độ truyền)**, đơn vị `bits/sec` (bps, Kbps, Mbps, Gbps).
   - **Bộ chuyển mạch gói (*Packet switches*):** Chủ yếu là **Router** (bộ định tuyến) và **Switch** (bộ chuyển mạch), bertugas nhận và chuyển tiếp các **gói tin (*packets*)** — từng mảnh nhỏ của dữ liệu.
2. **Góc nhìn Dịch vụ (*Services View*):**
   - Internet là **hạ tầng cung cấp dịch vụ** cho các ứng dụng phân tán (Web, video streaming, game online, email, VoIP).
   - Cung cấp **giao diện lập trình (*API / Socket interface*)** cho phép ứng dụng gửi/nhận dữ liệu qua mạng — tương tự như cách dịch vụ bưu điện quy định cách bỏ thư vào thùng thư để thư đến đúng người nhận.

### 1.2. Giao thức (*Protocol*) là gì?
**Giao thức** định nghĩa **ba yếu tố bắt buộc**:
1. **Định dạng (*Format*)** của thông điệp được trao đổi.
2. **Thứ tự (*Order*)** gửi và nhận thông điệp giữa các thực thể mạng.
3. **Hành động (*Actions*)** được thực hiện khi gửi, nhận một thông điệp hoặc khi xảy ra sự kiện (ví dụ: hết thời gian chờ *timeout*).

| Tiêu chí | Giao thức Con người | Giao thức Máy tính |
| :--- | :--- | :--- |
| **Ví dụ** | A: *"Mấy giờ rồi?"* → B: *"2:00 PM"* | `TCP connection request` → `TCP connection response` → truyền dữ liệu |
| **Thực thể** | Con người | Phần cứng & phần mềm (host, router, server) |
| **Thông điệp** | Ngôn ngữ tự nhiên | Chuỗi bit (`0` và `1`) có cấu trúc |
| **Hành động** | Trả lời, phản ứng theo ngữ cảnh | Thiết lập kết nối, cấp phát tài nguyên, truyền/bỏ gói |
| **Quy chuẩn** | Quy tắc giao tiếp xã hội | Tiêu chuẩn **IETF / RFC** (*Request for Comments*) |

> **Lưu ý Giảng viên BK:** Khi gặp câu hỏi *"Giao thức quy định điều gì?"*, hãy nhớ đủ cả **3 vế: Định dạng — Thứ tự — Hành động**. Một ví dụ kinh điển là khi bạn gõ `www.hcmut.edu.vn` vào trình duyệt: (1) DNS phân giải tên miền thành IP, (2) TCP bắt tay 3 bước, (3) HTTP gửi `GET /`, (4) Server phản hồi `200 OK` (thành công) hoặc `404 Not Found` / timeout (thất bại).

## 2. Biên mạng (*Network Edge*) và Lõi mạng (*Network Core*)

### 2.1. Biên mạng (*The Network Edge*)
Là nơi dữ liệu bắt đầu và kết thúc hành trình, gồm 2 thành phần:
- **Hosts (End systems):** Bao gồm **Clients** (máy cá nhân, điện thoại) và **Servers** (thường đặt tại các *Data Center* lớn).
- **Mạng truy cập (*Access Networks*):** Kết nối vật lý từ thiết bị đầu cuối đến **Edge Router** đầu tiên:
  - *Gia đình (Home):* DSL, Cable (cáp đồng trục HFC), FTTH (cáp quang tới nhà), Wi-Fi.
  - *Doanh nghiệp (Enterprise):* Ethernet, Wi-Fi tổ chức.
  - *Di động (Mobile):* Mạng tế bào 4G / 5G.

### 2.2. Lõi mạng (*The Network Core*): Chuyển mạch gói vs. Chuyển mạch kênh

| Tiêu chí | Chuyển mạch gói (*Packet Switching*) | Chuyển mạch kênh (*Circuit Switching*) |
| :--- | :--- | :--- |
| **Cơ chế phân bổ tài nguyên** | **Chia sẻ linh hoạt** theo nhu cầu; dữ liệu chia thành các gói (*packets*) | **Đặt trước và giữ cố định** (*reserved*) một mạch riêng cho suốt cuộc gọi |
| **Ví dụ điển hình** | Internet hiện đại | Mạng điện thoại truyền thống (PSTN) |
| **Ưu điểm** | Rất hiệu quả cho dữ liệu bùng nổ (*bursty data*); không cần bước thiết lập cuộc gọi (*no call setup*) | Hiệu năng ổn định, đảm bảo băng thông và độ trễ cố định |
| **Nhược điểm** | Có thể xảy ra tắc nghẽn (**delay / queueing / packet loss**) khi tải cao | **Lãng phí băng thông** khi người dùng im lặng/nhàn rỗi |

### 2.3. Kỹ thuật ghép kênh trong Chuyển mạch kênh: FDM vs. TDM
- **FDM (*Frequency Division Multiplexing* — Ghép kênh theo tần số):** Chia phổ tần số đường truyền thành các băng tần con riêng biệt; mỗi người dùng truyền liên tục theo thời gian trên dải tần hẹp của mình.
- **TDM (*Time Division Multiplexing* — Ghép kênh theo thời gian):** Chia thời gian thành các khung lặp lại gồm nhiều khe (*slots*); mỗi người dùng truyền ở **toàn bộ băng thông** nhưng chỉ trong khe thời gian được cấp.

### 2.4. Lưu và chuyển tiếp (*Store-and-Forward*) & Hàng đợi (*Queueing*)
- **Store-and-forward:** Router phải nhận **toàn bộ gói tin dài $L$ bits** rồi mới bắt đầu đẩy gói tin đó ra đường truyền tiếp theo.
- Nếu gói tin đi qua **$N$ liên kết nối tiếp** (tức $N-1$ router) đều có tốc độ $R$ bps (bỏ qua trễ xử lý, hàng đợi, lan truyền):
  $$d_{\text{end-to-end}} = N \cdot \frac{L}{R}$$
- **Ví dụ 1 (1 chặng):** Gói tin $L = 10\text{ Kbits} = 10^4\text{ bits}$, đường truyền $R = 100\text{ Mbps} = 10^8\text{ bps}$:
  $$d_{\text{trans}} = \frac{10^4}{10^8} = 10^{-4}\text{ s} = 0.1\text{ ms}$$
- **Xếp hàng & Mất gói (*Queueing and Loss*):** Nếu tốc độ bit đến router vượt quá tốc độ phục vụ của cổng ra trong một khoảng thời gian, gói tin phải nằm trong **bộ đệm (*buffer / queue*)**. Khi bộ đệm đầy, gói tin mới đến sẽ bị **đánh rơi (*dropped / lost*)**.

### 2.5. Ví dụ so sánh định lượng: Circuit Switching vs. Packet Switching
Cho đường truyền dùng chung $R = 1\text{ Gbps} = 1000\text{ Mbps}$. Mỗi người dùng cần $100\text{ Mbps}$ khi hoạt động (*active*), và chỉ hoạt động $p = 10\% = 0.1$ thời gian:
- **Chuyển mạch kênh:** Tối đa cố định $\dfrac{1000}{100} = 10$ người dùng.
- **Chuyển mạch gói:** Nếu có **$N = 35$ người dùng**, số người đồng thời hoạt động tuân theo phân phối nhị thức $X \sim \text{Binomial}(35, 0.1)$. Xác suất xảy ra quá tải ($> 10$ người cùng gửi):
  $$P(X > 10) = \sum_{k=11}^{35} \binom{35}{k} (0.1)^k (0.9)^{35-k} \approx 0.00037 < 0.0004$$
  → Phục vụ được gấp **3.5 lần** số người dùng với rủi ro tắc nghẽn cực thấp ($< 0.04\%$)!

> **Lưu ý Giảng viên BK:** Câu hỏi xác suất nhóm $N$ người dùng chung đường truyền $R$ rất hay xuất hiện ở Chương 1! Với xác suất *cả $k$ người cùng gửi đồng thời* độc lập thì nhân trực tiếp: $p^k$ (ví dụ 4 người, mỗi người 30% → $0.3^4 = 0.0081$).

### 2.6. Hai chức năng cốt lõi của Lõi mạng & Cấu trúc "Mạng của các mạng"
1. **Chuyển tiếp (*Forwarding / Switching*):** Hành động **cục bộ** tại mỗi router — đọc giá trị header của gói tin đến, tra cứu **bảng chuyển tiếp cục bộ (*local forwarding table*)**, rồi đẩy ra cổng ra tương ứng.
2. **Định tuyến (*Routing*):** Hành động **toàn cục** — dùng thuật toán định tuyến để xác định lộ trình tối ưu từ nguồn tới đích và điền dữ liệu vào bảng chuyển tiếp của từng router.

**Cấu trúc phân cấp Internet (*Network of Networks*):**
`End Users & Access Networks` ↔ `Regional ISP` ↔ `Tier-1 / Global ISP` (peering chéo ở lõi). Ngoài ra, các **Content Providers** lớn (Google, Meta, Microsoft, TikTok) tự xây mạng riêng kết nối thẳng xuống các ISP khu vực / IXP để rút ngắn độ trễ và giảm chi phí băng thông.

## 3. Hiệu năng mạng: Độ trễ (*Delay*), Mất gói (*Loss*) & Thông lượng (*Throughput*)

### 3.1. Bốn thành phần độ trễ tại một nút (*Nodal Delay*)
$$d_{\text{nodal}} = d_{\text{proc}} + d_{\text{queue}} + d_{\text{trans}} + d_{\text{prop}}$$

1. **Độ trễ xử lý ($d_{\text{proc}}$):** Kiểm tra lỗi bit, đọc header để chọn cổng ra (thường rất nhỏ, cỡ micro-giây hoặc nhỏ hơn).
2. **Độ trễ xếp hàng ($d_{\text{queue}}$):** Thời gian gói tin nằm chờ trong hàng đợi của router. Biến thiên ngẫu nhiên phụ thuộc vào mức độ tắc nghẽn.
3. **Độ trễ truyền phát ($d_{\text{trans}}$ — *Transmission Delay*):** Thời gian đẩy **toàn bộ gói tin** lên đường truyền:
   $$d_{\text{trans}} = \frac{L}{R}$$
   *(với $L$: độ dài gói tin tính bằng **bits**, $R$: băng thông tính bằng **bps**)*.
4. **Độ trễ lan truyền ($d_{\text{prop}}$ — *Propagation Delay*):** Thời gian để **một bit** chạy dọc đường truyền vật lý dài $d$ mét với tốc độ lan truyền $s$ ($\approx 2 \times 10^8\text{ m/s}$ trong cáp đồng/quang):
   $$d_{\text{prop}} = \frac{d}{s}$$

### 3.2. Bài toán mẫu kinh điển: Phép ẩn dụ Đoàn xe (*Caravan Analogy*)
Đoàn $10$ xe ($\sim 10$ bits), trạm thu phí cách nhau $d = 100\text{ km}$:
- **Kịch bản A:** Tốc độ xe $s = 100\text{ km/h}$, phục vụ tại trạm $12\text{ s/xe}$.
  - Thời gian đẩy cả 10 xe qua trạm 1: $d_{\text{trans}} = 10 \times 12 = 120\text{ s} = 2\text{ phút}$.
  - Thời gian xe cuối chạy tới trạm 2: $d_{\text{prop}} = \frac{100}{100} = 1\text{ giờ} = 60\text{ phút}$.
  - Tổng thời gian: $2 + 60 = \mathbf{62\text{ phút}}$.
- **Kịch bản B:** Xe chạy nhanh $s = 1000\text{ km/h}$, nhưng trạm phục vụ chậm $1\text{ phút/xe}$.
  - Xe thứ 1 rời trạm 1 lúc $t = 1\text{ phút}$, mất $\frac{100}{1000} = 6\text{ phút}$ để đến trạm 2 → tới trạm 2 lúc $t = \mathbf{7\text{ phút}}$!
  - Tại thời điểm đó chỉ mới có 7 xe qua trạm 1 → **bit đầu tiên đã tới router đích trong khi các bit cuối vẫn chưa rời router gửi!**

### 3.3. Cường độ lưu lượng (*Traffic Intensity*)
Đặt $a$ là tốc độ gói tin đến trung bình (`packets/sec`), $L$ là kích thước gói (`bits`), $R$ là tốc độ đường truyền (`bps`). **Cường độ lưu lượng** được định nghĩa là:
$$I = \frac{L \cdot a}{R}$$
- $I \approx 0$: Độ trễ xếp hàng trung bình rất nhỏ.
- $I \to 1$: Độ trễ xếp hàng tăng vọt theo hàm tiệm cận đứng.
- $I > 1$: Tốc độ bit đến lớn hơn tốc độ phục vụ → hàng đợi tăng vô hạn, độ trễ trung bình tiến tới $\infty$ và mất gói liên tục.

### 3.4. Công cụ đo thực tế `traceroute`
- Gửi **3 gói thăm dò (*probes*)** cho mỗi bước $i = 1, 2, 3, \dots$ với giá trị trường `TTL = i` để buộc router thứ $i$ trả về bản tin **ICMP Time Exceeded** và đo RTT.
- **Nhận xét từ kết quả thực tế** (`gaia.cs.umass.edu` → `www.eurecom.fr`):
  - Bước nhảy vọt từ `22 ms` lên `104 ms` là do đi qua **liên kết xuyên đại dương**.
  - Một số hop sau có thể có độ trễ **nhỏ hơn hop trước** (ví dụ `112 ms` → `111 ms`) vì độ trễ xếp hàng thay đổi ngẫu nhiên giữa các gói probe hoặc đường về khác nhau.
  - Dấu `* * *` nghĩa là gói thăm dò bị mất hoặc router chặn phản hồi ICMP.

### 3.5. Thông lượng (*Throughput*) & Liên kết cổ chai (*Bottleneck Link*)
- **Thông lượng** là tốc độ truyền bit thực tế (bps) giữa nguồn và đích. Bị giới hạn bởi **liên kết chậm nhất (*bottleneck link*)** trên đường đi:
  $$\text{Throughput} = \min(R_s, R_c, R_{\text{core}})$$
- Nếu có $10$ kết nối chia sẻ công bằng một đường trục lõi tốc độ $R$:
  $$\text{Throughput per connection} = \min\left(R_c,\; R_s,\; \frac{R}{10}\right)$$
- **Bài tập mẫu tính thời gian truyền file:** Gửi file $F = 4{,}000{,}000\text{ bits}$ qua 3 chặng liên tiếp $R_1 = 500\text{ kbps}$, $R_2 = 2\text{ Mbps}$, $R_3 = 1\text{ Mbps}$ (bỏ qua trễ truyền từng gói lẻ / truyền dạng pipeline):
  $$\text{Bottleneck} = \min(0.5, 2, 1)\text{ Mbps} = 500\text{ kbps} \implies T \approx \frac{4{,}000{,}000}{500{,}000} = \mathbf{8\text{ giây}}$$

> **Lưu ý Giảng viên BK:** Luôn đổi đúng đơn vị! **Byte vs. bit** ($1\text{ Byte} = 8\text{ bits}$), và trong tốc độ truyền mạng: $1\text{ kbps} = 10^3\text{ bps}$, $1\text{ Mbps} = 10^6\text{ bps}$, $1\text{ Gbps} = 10^9\text{ bps}$. Đọc kỹ đề hỏi *một gói tin store-and-forward* ($L/R_1 + L/R_2 + \dots$) hay *cả file lớn qua bottleneck* ($F / \min R_i$).

## 4. Kiến trúc Phân tầng (OSI vs. TCP/IP) & Đóng gói dữ liệu (*Encapsulation*)

### 4.1. Tại sao phải phân tầng?
1. **Cấu trúc tường minh (*Explicit structure*):** Dễ nhận diện mối quan hệ giữa các thành phần trong một hệ thống cực kỳ phức tạp.
2. **Mô-đun hóa (*Modularization*):** Dễ bảo trì và nâng cấp — thay đổi cài đặt bên trong một tầng hoàn toàn **trong suốt (*transparent*)** với các tầng còn lại.

### 4.2. So sánh mô hình OSI (7 tầng) và Internet TCP/IP (5 tầng)

| Mô hình OSI (7 tầng) | TCP/IP (5 tầng) | PDU (Đơn vị dữ liệu) | Chức năng & Giao thức tiêu biểu |
| :--- | :--- | :--- | :--- |
| 7. Application | **5. Application** | **Message** | Giao tiếp ứng dụng: `HTTP, SMTP, IMAP, DNS, FTP` |
| 6. Presentation | *(gộp vào App)* | Data | Định dạng, nén, mã hóa/giải mã dữ liệu |
| 5. Session | *(gộp vào App)* | Data | Thiết lập, duy trì, đồng bộ phiên làm việc |
| 4. Transport | **4. Transport** | **Segment** | Truyền tiến trình → tiến trình (*process-to-process*): `TCP, UDP` |
| 3. Network | **3. Network** | **Datagram** (Packet) | Định tuyến từ nguồn → đích giữa các host: `IP, OSPF, BGP, ICMP` |
| 2. Data Link | **2. Link** | **Frame** | Truyền giữa 2 nút kề nhau trên 1 chặng: `Ethernet, Wi-Fi (802.11), ARP` |
| 1. Physical | **1. Physical** | **Bit** | Phát bit `0/1` lên cáp đồng, cáp quang, sóng vô tuyến |

*(Lưu ý: Trong một số đề thi cũ theo giáo trình TCP/IP 4 tầng, tầng Link & Physical được gộp chung thành **Network Access**, tầng Network gọi là **Internet** — nên IP nằm ở tầng 2 tính từ dưới lên trong mô hình 4 tầng, hoặc tầng 3 trong mô hình 5 tầng và OSI 7 tầng.)*

### 4.3. Quá trình đóng gói (*Encapsulation*) đầu-cuối
- Tại **máy gửi (Host):** Đi từ trên xuống, mỗi tầng bọc thêm header của riêng mình:
  `Message (M)` → `Segment [H_t | M]` → `Datagram [H_n | H_t | M]` → `Frame [H_l | H_n | H_t | M]` → `Bits`.
- **Switch (L2):** Chỉ cài đặt **2 tầng dưới** (*Physical, Link*) — đọc `H_l` (MAC đích) để chuyển tiếp.
- **Router (L3):** Chỉ cài đặt **3 tầng dưới** (*Physical, Link, Network*) — gỡ `H_l` cũ, đọc `H_n` (IP đích) để định tuyến, rồi đóng lại bằng `H_l'` mới cho chặng tiếp theo.
- Tại **máy nhận (Host):** Đi từ dưới lên (*Decapsulation*), bóc tách lần lượt từng header để trả lại `M` nguyên vẹn cho ứng dụng.

## 5. An ninh mạng cơ bản (*Network Security*) & Lịch sử Internet

### 5.1. Ba kiểu tấn công mạng cơ bản
1. **Nghe lén gói tin (*Packet Sniffing*):** Trên môi trường quảng bá (Wi-Fi, shared Ethernet), card mạng ở chế độ hỗn tạp (*promiscuous mode*) đọc và ghi lại mọi gói tin đi qua (công cụ: **Wireshark**).
2. **Giả mạo danh tính (*IP Spoofing*):** Kẻ tấn công chèn gói tin mang địa chỉ IP nguồn giả mạo (*false source address*).
3. **Từ chối dịch vụ (*DoS / DDoS*):** Chiếm quyền nhiều máy tính tạo mạng **botnet**, đồng loạt dội lưu lượng rác vào mục tiêu (*target*) làm cạn kiệt băng thông/tài nguyên máy chủ.

### 5.2. Năm tuyến phòng thủ chính
- **Xác thực (*Authentication*):** Chứng minh đúng danh tính (ví dụ: thẻ SIM trong mạng di động).
- **Bảo mật / Bí mật (*Confidentiality*):** Dùng **mã hóa (*encryption*)**.
- **Kiểm tra toàn vẹn (*Integrity checks*):** Dùng **chữ ký số (*digital signatures*)** phát hiện chỉnh sửa dữ liệu.
- **Hạn chế truy cập (*Access restrictions*):** Dùng **VPN** có bảo vệ mật khẩu.
- **Tường lửa (*Firewalls*):** Các thiết bị trung gian (*middleboxes*) lọc lưu lượng theo nguyên tắc mặc định chặn (*off-by-default*) và chống DoS.

### 5.3. Các cột mốc lịch sử Internet quan trọng
- **1961–1972:** Kleinrock (lý thuyết xếp hàng cho chuyển mạch gói, 1961), Paul Baran (1964), ARPAnet (1969), NCP & email đầu tiên (1972, 15 nút).
- **1970–1980:** ALOHAnet (1970), **Cerf & Kahn (1974)** với 4 nguyên lý liên mạng (*tối giản/tự trị, best-effort, định tuyến phi trạng thái, điều khiển phi tập trung*), Ethernet (1976).
- **1982–1988:** SMTP (1982), **TCP/IP chính thức & DNS (1983)**, FTP (1985), TCP congestion control (1988).
- **1990s–2000s:** Tắt ARPAnet, thương mại hóa NSFnet (1991–1995), **Tim Berners-Lee** tạo ra HTML/HTTP, trình duyệt Mosaic (1994), bùng nổ P2P & an ninh mạng.

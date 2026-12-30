# Chương 5: Tầng Liên kết Dữ liệu & Mạng Cục bộ (LAN)

> Giáo trình ôn tập chi tiết theo toàn bộ 30 slide `ChuongV.pdf` học phần **CO3093 - Mạng máy tính** (ĐH Bách Khoa — ĐHQG-HCM).

## 1. Vai trò & Dịch vụ của Tầng Liên kết Dữ liệu (Layer 2)

### 1.1. Tầng Liên kết trong bức tranh tổng thể
- **Tầng 2 (*Link Layer*)** chịu trách nhiệm di chuyển **Datagram** qua **từng chặng đơn lẻ (*hop-by-hop / link*)** giữa hai nút kề nhau (host ↔ switch ↔ router).
- Phép tương đồng du lịch: *Hành khách* = Datagram; *Đại lý lên lộ trình* = Routing Algorithm (Tầng 3); *Phương tiện vận chuyển từng chặng* = Giao thức Tầng 2 (Ethernet, Wi-Fi...).
- **Vị trí triển khai:** Phần lớn chức năng Tầng 2 (Framing, CSMA/CD, CRC) được cài đặt bằng **phần cứng trên Card mạng (NIC — Network Adapter)** để đạt tốc độ cao; các tầng cao hơn (App, Transport, Network) nằm trong **phần mềm / Hệ điều hành**.

### 1.2. Bốn trụ cột dịch vụ của Tầng Liên kết
1. **Đóng gói khung (*Framing*):** Bọc Datagram bằng Header và Trailer thành **Frame**.
2. **Phân phối tin cậy (*Reliable Delivery*):** Cơ chế ACK/truyền lại (thường chỉ bật trên môi trường nhiễu cao như Wi-Fi, không bật trên cáp quang/Ethernet có dây).
3. **Kiểm soát luồng (*Flow Control*):** Điều tiết tốc độ giữa hai nút liền kề.
4. **Phát hiện & Sửa lỗi (*Error Detection & Correction*):** Loại bỏ khung lỗi hoặc tự phục hồi bit lỗi.

> **Lưu ý Giảng viên BK:** *Tại sao Wi-Fi vẫn cần ACK/Retransmission ở Tầng 2 dù TCP ở Tầng 4 đã có?* Vì môi trường vô tuyến nhiễu rất cao: nếu chờ TCP phát hiện mất gói qua *timeout* đầu-cuối, sẽ rất chậm và làm lãng phí băng thông toàn tuyến Internet chỉ vì lỗi ở chặng cuối (*last mile*). **Khôi phục lỗi cục bộ (*Local Recovery*)** ở Tầng 2 nhanh và hiệu quả hơn nhiều.

## 2. Phát hiện và Sửa lỗi (EDC, Parity, FEC & CRC)

### 2.1. Nguyên lý EDC (*Error Detection and Correction*)
- Bên gửi tính thêm chuỗi bit kiểm tra **EDC** từ dữ liệu $D$ rồi gửi $[D \mid EDC]$.
- Bên nhận nhận $[D' \mid EDC']$ sau khi qua môi trường nhiễu, chạy thuật toán kiểm tra: **Pass** → đẩy lên Tầng Mạng; **Fail** → hủy/yêu cầu gửi lại.
- **Lưu ý quan trọng:** Không có thuật toán EDC nào đảm bảo 100%; luôn tồn tại xác suất nhỏ các bit lỗi tự bù trừ nhau qua mặt thuật toán kiểm tra.

### 2.2. Parity 1D vs. Parity 2D (Tự sửa lỗi — FEC)
- **Parity 1D (Chẵn/Lẻ 1 chiều):** Thêm 1 bit parity để tổng số bit `1` luôn chẵn (even parity) hoặc lẻ (odd parity). **Chỉ phát hiện được số lẻ bit lỗi**, không biết vị trí bit sai.
- **Parity 2D (Ma trận chẵn lẻ 2 chiều):** Xếp dữ liệu thành ma trận hàng × cột, thêm **cột parity** và **hàng parity**.
  - Khi 1 bit bị lật, cả **hàng** và **cột** chứa bit đó đều báo lỗi → **giao điểm chỉ đích danh tọa độ bit lỗi** → lật ngược lại để **tự sửa lỗi (*Forward Error Correction — FEC*)** ngay tại máy thu không cần truyền lại!
  - Rất hữu ích trong truyền phát âm thanh/video thời gian thực.

### 2.3. Kiểm tra phần dư tuần hoàn — CRC (*Cyclic Redundancy Check*)
- Cho khối dữ liệu $D$ dài $d$ bits và **đa thức sinh (*Generator*)** $G$ dài **$r + 1$ bits** (hai bên thỏa thuận trước, bit đầu là `1`).
- **Tại bên gửi:**
  1. Gắn $r$ bit `0` vào cuối $D$ (tương đương phép nhân $D \cdot 2^r$).
  2. Thực hiện phép **chia Modulo-2 (phép XOR, không mượn/không nhớ)** của $D \cdot 2^r$ cho $G$ để tìm phần dư **$R$** dài **$r$ bits**:
     $$D \cdot 2^r \oplus R \equiv 0 \pmod{G}$$
  3. Gửi khung $\langle D, R \rangle$ (dài $d + r$ bits).
- **Tại bên nhận:** Chia $\langle D', R' \rangle$ cho $G$ theo modulo-2. Nếu **số dư = 0** → dữ liệu hợp lệ; khác 0 → có lỗi.
- **Ưu điểm:** Cài đặt trực tiếp bằng phần cứng trên NIC, phát hiện **mọi lỗi chùm (*burst errors*) có độ dài $\le r$ bits**.

> **Ví dụ mẫu tính CRC:** Giả sử $D = 101110$, $G = 1001$ ($r = 3$).
> 1. Gắn 3 số 0: $D \cdot 2^3 = 101110000$.
> 2. Chia modulo-2 (XOR) cho `1001`:
>    - `1011 ^ 1001 = 0010` → hạ `1` → `1010 ^ 1001 = 011` → hạ `00` → `1100 ^ 1001 = 101` → hạ `0` → `1010 ^ 1001 = 011` → hạ `0` → `110`...
>    - Phần dư cuối cùng chính là $R = 011$ (3 bits). Kiểm chứng lại bằng tay theo từng đề bài! *(Ghi chú: phép XOR là $0\oplus 0=0,\ 1\oplus 1=0,\ 1\oplus 0=1$.)*

## 3. Giao thức Đa truy cập (*Multiple Access Protocols — MAC*)

Khi nhiều nút dùng chung một kênh quảng bá (*broadcast channel*) và phát đồng thời, tín hiệu sẽ bị **xung đột (*collision*)** và hỏng hoàn toàn. Giao thức MAC quy định *"ai được quyền truyền và khi nào"*.

### 3.1. Bảng so sánh 3 nhóm giao thức Đa truy cập

| Tiêu chí | Phân chia kênh (*Channel Partitioning*) | Truy cập ngẫu nhiên (*Random Access*) | Truyền luân phiên (*Taking Turns*) |
| :--- | :--- | :--- | :--- |
| **Ví dụ** | TDMA, FDMA | ALOHA, Slotted ALOHA, CSMA, **CSMA/CD**, **CSMA/CA** | Polling, Token Ring |
| **Ưu điểm** | Không bao giờ xung đột; công bằng | Khi chỉ 1 nút gửi đạt **100% tốc độ kênh $R$**; phân tán | Cân bằng tốt giữa hiệu năng tải nhẹ và tải nặng |
| **Nhược điểm** | Lãng phí băng thông khi kênh/nút rảnh (chia sẻ tĩnh) | Dễ xảy ra xung đột khi tải cao (*high load*) | Độ trễ hỏi vòng; rủi ro điểm lỗi trung tâm (*Single point of failure*) |

### 3.2. Chi tiết các kỹ thuật quan trọng
- **TDMA / FDMA:** Chia tĩnh theo khe thời gian hoặc dải tần — triệt tiêu xung đột nhưng 1 nút vẫn bị giới hạn tốc độ ngay cả khi các nút khác rảnh.
- **Slotted ALOHA:** Chia thời gian thành các khe bằng nhau; **bắt buộc các nút phải đồng bộ thời gian** để chỉ bắt đầu truyền ở đầu mỗi khe.
- **CSMA (*Carrier Sense Multiple Access*):** Nguyên tắc **"nghe trước khi nói"** (*listen before transmit*). Tuy nhiên vẫn xảy ra xung đột do **độ trễ lan truyền (*propagation delay*)**: nút D lắng nghe thấy kênh rỗi ngay lúc tín hiệu của nút A đang trên đường tới chưa kịp chạm tới D!
- **CSMA/CD (*Collision Detection* — Ethernet cũ):** Vừa nghe vừa phát hiện đụng độ (*detect*); khi phát hiện xung đột thì **ngừng truyền ngay**, chờ một khoảng thời gian ngẫu nhiên (*binary exponential backoff*) rồi mới gửi lại.
- **Case Study thực tế — DOCSIS (Internet cáp đồng trục):**
  - *Downstream:* Dùng **FDM**, không xung đột vì CMTS độc quyền phát.
  - *Upstream:* Kết hợp **TDM (70% khung thời gian để truyền dữ liệu)** + **Random Access (30% để gửi yêu cầu xin cấp khe TDM)** — tối ưu cả hiệu suất lẫn độ trễ.

## 4. Địa chỉ MAC & Giao thức ARP

### 4.1. So sánh Địa chỉ MAC vs. Địa chỉ IP

| Tiêu chí | Địa chỉ MAC | Địa chỉ IP (IPv4) |
| :--- | :--- | :--- |
| **Bản chất** | Như **số CCCD** — định danh vật lý gắn với NIC | Như **địa chỉ nhà** — định danh logic theo vị trí mạng |
| **Độ dài & Biểu diễn** | **48 bits (6 bytes)**, hệ Hex (`1A-23-F9-CD-06-9B`) | **32 bits (4 bytes)**, thập phân có chấm (`192.168.1.10`) |
| **Tính di động** | Cố định; mang laptop sang mạng khác MAC giữ nguyên | Thay đổi theo subnet kết nối |
| **Broadcast Address** | **`FF-FF-FF-FF-FF-FF`** | `255.255.255.255` (hoặc broadcast của subnet) |
| **Tầng hoạt động** | Tầng 2 (Data Link) | Tầng 3 (Network) |

### 4.2. Cơ chế hoạt động của ARP (*Address Resolution Protocol*)
Mục tiêu: Ánh xạ **Địa chỉ IP → Địa chỉ MAC** trong phạm vi **cùng một Subnet**.
1. **ARP Query (Broadcast):** Máy gửi phát khung có MAC đích = `FF-FF-FF-FF-FF-FF`: *"Ai có IP X, trả lời MAC cho tôi!"*
2. **Switch phát tán (*flood*):** Mọi máy trong LAN đều nhận và kiểm tra IP.
3. **ARP Reply (Unicast):** **Chỉ duy nhất máy có IP = X** phản hồi trực tiếp MAC của nó cho máy gửi.
4. **ARP Table (Caching):** Lưu ánh xạ `[IP, MAC, TTL]` vào bộ nhớ đệm (TTL thường khoảng **20 phút**).

> **Lưu ý Giảng viên BK — Bẫy thi kinh điển "Gửi khác Subnet":**
> Nếu máy A (`192.168.1.10`) muốn gửi gói tin cho máy B (`172.16.1.20` — **khác Subnet**):
> - A **KHÔNG** dùng ARP để hỏi MAC của B (vì Router chặn gói Broadcast ở ranh giới Subnet).
> - A dùng ARP để hỏi MAC của **Default Gateway (cổng Router nối vào Subnet của A)**.
> - Frame từ A gửi tới Router có: **`IP nguồn = A`, `IP đích = B`, `MAC nguồn = A`, `MAC đích = Router Gateway`**.
> - **Quy tắc vàng:** Xuyên suốt nhiều Router, **địa chỉ IP giữ nguyên**, còn **địa chỉ MAC thay đổi tại từng chặng (*hop-by-hop*)**!
> - Ngoài ra, mỗi **giao diện (interface)** của Router nằm trên một LAN riêng sẽ có **một bảng ARP riêng** (Router nối 2 LAN có 2 bảng ARP).

## 5. Ethernet & Thiết bị chuyển mạch (Switch)

### 5.1. Tiến hóa Ethernet & Đặc tính dịch vụ
- Tiến hóa: **Bus (cáp đồng trục, CSMA/CD)** → **Hub-based Star (1 miền đụng độ chung)** → **Switch-based Star hiện đại (Full-duplex, không còn đụng độ, không cần CSMA/CD)**.
- Đặc tính dịch vụ Ethernet: **Phi kết nối (*Connectionless*)** và **Không tin cậy (*Unreliable*)** — khung bị lỗi CRC sẽ bị hủy lặng lẽ, việc khôi phục giao cho TCP ở Tầng 4.

### 5.2. Cấu trúc khung Ethernet (*Ethernet Frame*)
`[ Preamble (8B) | Dest MAC (6B) | Src MAC (6B) | Type (2B) | Data/Payload (46–1500B) | CRC (4B) ]`
- **Preamble (8 bytes):** 7 byte đầu `10101010`, byte thứ 8 (SFD) `10101011` — dùng để đánh thức adapter nhận và đồng bộ xung nhịp (*clock synchronization*).
- **Dest / Src MAC (6 bytes mỗi trường):** Địa chỉ vật lý đích và nguồn.
- **Type (2 bytes):** Phân kênh (*demultiplexing*) cho biết giao thức Tầng 3 bên trong (ví dụ: IPv4, IPv6, ARP).
- **Data / Payload (46–1500 bytes):** Chứa IP datagram; nếu dữ liệu nhỏ hơn 46 bytes sẽ tự chèn *padding*.
- **CRC (4 bytes):** Kiểm tra lỗi; sai sẽ hủy khung.
- *(Bẫy thi hay gặp: Frame Ethernet **KHÔNG** có trường Số thứ tự — Sequence Number!)*

### 5.3. Thiết bị Switch & Thuật toán Tự học (*Self-Learning*)
4 đặc tính của Switch (Tầng 2): **Lưu trữ & chuyển tiếp (*Store-and-forward*)**, **Tách biệt miền đụng độ** (mỗi cổng = 1 collision domain), **Trong suốt (*Transparent*)** với host, **Cắm là chạy (*Plug-and-play*)**.

**Bảng chuyển mạch (*Switch Table*):** Gồm 3 cột `[MAC Address | Interface | TTL]`.
Mỗi khi nhận được một frame đến ở cổng `P` với `Src MAC = S` và `Dest MAC = D`:
1. **HỌC (*Learn*):** Ghi nhận cặp `(S, P, TTL)` vào bảng chuyển mạch.
2. **TRA CỨU (*Lookup*):** Tìm `D` trong bảng:
   - **Không thấy (*Miss*):** Phát tán (**Flood**) ra tất cả các cổng **trừ cổng `P`**.
   - **Thấy ở cổng khác (`Q ≠ P`):** Chuyển tiếp (**Forward**) đúng ra cổng `Q`.
   - **Thấy ở cùng cổng (`Q == P`):** Hủy/Lọc (**Filter**) vì đích nằm cùng phía cổng đến.

### 5.4. So sánh Hub vs. Switch vs. Router

| Tiêu chí | Hub (Repeater đa cổng) | Switch (Bridge đa cổng) | Router |
| :--- | :--- | :--- | :--- |
| **Tầng OSI** | Tầng 1 (Physical) | Tầng 2 (Data Link) | Tầng 3 (Network) |
| **Địa chỉ xử lý** | Không xử lý địa chỉ | **MAC Address** (48-bit) | **IP Address** (32/128-bit) |
| **Miền đụng độ (*Collision Domain*)** | **1 miền chung** (rất dễ đụng độ) | **1 miền / mỗi cổng** (tách biệt) | **1 miền / mỗi cổng** (tách biệt) |
| **Miền quảng bá (*Broadcast Domain*)** | **1 miền chung** | **1 miền chung** *(trừ khi chia VLAN)* | **1 miền / mỗi cổng** (chặn broadcast) |
| **Cơ chế lập bảng** | Không có bảng | Tự học (*Self-learning / Plug-and-play*) | Giao thức định tuyến (OSPF/BGP) hoặc tĩnh |

## 6. Mạng cục bộ ảo — VLAN & Chuẩn gắn thẻ IEEE 802.1Q

### 6.1. Tại sao cần VLAN?
Khi nối hàng trăm máy chung một hệ thống Switch phẳng:
1. **Thiếu cách ly & bảo mật** giữa các phòng ban (ví dụ: Khoa CS và Khoa Điện).
2. **Bão quảng bá (*Broadcast Storm*):** Các gói ARP, DHCP lan ra toàn mạng gây lãng phí băng thông.
3. **Khó quản trị khi di chuyển (*Mobility*):** Nhân sự đổi tầng/tòa nhà phải kéo dây lại.

### 6.2. Port-based VLAN & Đường Trunk 802.1Q
- **Port-based VLAN:** Quản trị viên chia các cổng của 1 Switch vật lý thành nhiều nhóm logic độc lập (ví dụ: cổng 1–8 thuộc `VLAN 10`, cổng 9–16 thuộc `VLAN 20`). Broadcast của VLAN 10 **không** sang được VLAN 20.
- **Giao tiếp liên VLAN:** Muốn máy ở VLAN 10 gửi dữ liệu sang VLAN 20, **bắt buộc phải đi qua Router (Tầng 3)**.
- **Đường Trunk (802.1Q):** Dùng **1 dây cáp vật lý duy nhất** nối giữa các Switch để vận chuyển lưu lượng của nhiều VLAN khác nhau bằng cách chèn thêm **4-byte VLAN Tag** vào giữa `Src MAC` và `Type` của khung Ethernet:
  - **TPID (2 bytes):** Giá trị cố định `0x8100` báo hiệu khung 802.1Q.
  - **TCI (2 bytes):** Gồm **12-bit VLAN ID** (định danh tối đa $2^{12}$ VLAN) và **3-bit độ ưu tiên**.
  - Lưu ý: Khi chèn/bóc Tag 802.1Q, Switch **bắt buộc phải tính lại trường CRC** ở cuối khung!

## 7. Hướng dẫn giải dạng bài đếm Collision Domain & Broadcast Domain

### 7.1. Quy tắc vàng theo tầng thiết bị
| Thiết bị | Tầng OSI | Chia *Collision Domain*? | Chia *Broadcast Domain*? | Quy tắc đếm nhanh |
| :--- | :---: | :---: | :---: | :--- |
| **Repeater, Hub** | Tầng 1 (Physical) | **Không** | **Không** | Gom chung toàn bộ thiết bị nối vào chúng thành **1 miền va chạm** |
| **Bridge, Switch** (không VLAN) | Tầng 2 (Data Link) | **Có (mỗi cổng = 1 CD)** | **Không** | Mỗi cổng hoạt động tạo 1 CD riêng; tất cả vẫn chung **1 BD** |
| **Switch có chia VLAN** | Tầng 2 (Logic) | **Có (mỗi cổng = 1 CD)** | **Có (mỗi VLAN = 1 BD)** | Mỗi cổng = 1 CD; mỗi VLAN độc lập = 1 BD |
| **Router** | Tầng 3 (Network) | **Có (mỗi cổng = 1 CD)** | **Có (mỗi cổng = 1 BD)** | Chặn cả va chạm lẫn gói broadcast Layer 2 |

### 7.2. Quy trình 3 bước đếm nhanh không bị bẫy
1. **Bước 1 — Đếm Broadcast Domain (BD):**
   - Tưởng tượng **xóa bỏ** Hub, Repeater và Switch (trừ đường chia VLAN).
   - Mỗi nhánh mạng độc lập bị ngăn cách bởi **Router** (hoặc **VLAN**) = **1 Broadcast Domain**. (Nhớ tính cả liên kết WAN nối giữa 2 Router!)
2. **Bước 2 — Gom cụm Layer 1:**
   - Gộp mọi nhóm máy tính nối nhau **chỉ qua Hub / Repeater** thành **1 khối duy nhất** (1 khối = 1 CD).
3. **Bước 3 — Đếm Collision Domain (CD):**
   - Đếm tổng số **liên kết điểm-điểm** bị cô lập bởi cổng **Switch / Bridge / Router** (mỗi dây cáp nối Switch–Host, Switch–Switch, Switch–Hub, Switch–Router, Router–Router = **1 CD**).
   - **Bẫy kinh điển:** Dây cáp uplink nối giữa **2 Switch** (hoặc **2 Router**) **chỉ tính là 1 CD** (đừng cộng thành 2 cổng = 2 CD!).

### 7.3. Các ví dụ giải mẫu kinh điển
1. **88 máy tính, 10 Hub và 2 Repeater (không có Switch hay Router):**
   - Mọi thiết bị đều chỉ ở Tầng 1 → **Collision Domain = `1`**, **Broadcast Domain = `1`**.
2. **Switch 8 cổng: 5 cổng cắm 5 máy tính, 3 cổng cắm 3 Hub (mỗi Hub 10 máy):**
   - Mỗi cổng Switch = 1 CD (cả nhánh Hub phía sau 1 cổng gom lại thành 1 CD) → **CD = `5 + 3 = 8`**, **BD = `1`**.
3. **2 Switch nối nhau bằng 1 cáp uplink; Switch 1 gắn 6 máy, Switch 2 gắn 8 máy (không VLAN):**
   - 6 dây (S1–host) + 8 dây (S2–host) + 1 dây uplink (S1–S2) → **CD = `6 + 8 + 1 = 15`**, **BD = `1`**.
4. **Router 2 cổng LAN: cổng 1 nối Switch (10 máy), cổng 2 nối Hub (12 máy):**
   - Phía Switch: 10 dây (S–host) + 1 dây (R–S) = `11 CD`.
   - Phía Hub: toàn bộ nhánh Hub + dây nối Router gom thành `1 CD`.
   - Tổng: **CD = `11 + 1 = 12`**, **BD = `2`** (do Router có 2 cổng LAN tách biệt).

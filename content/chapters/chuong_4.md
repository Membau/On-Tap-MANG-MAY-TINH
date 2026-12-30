# Chương 4: Tầng Mạng (*The Network Layer*)

> Giáo trình ôn tập chi tiết theo toàn bộ **170 slide** gồm `ChuongIV.1.pdf` (35 slide), `ChuongIV.2.pdf` (40 slide), `ChuongIV.3.pdf` (59 slide) và `ChuongIV.4.pdf` (36 slide) học phần **CO3093 - Mạng máy tính** (ĐH Bách Khoa — ĐHQG-HCM).

## 1. Mặt phẳng Dữ liệu (*Data Plane*) vs. Mặt phẳng Điều khiển (*Control Plane*) & Mô hình dịch vụ

### 1.1. Hai chức năng cốt lõi của Tầng Mạng
Tầng mạng truyền các **datagrams** từ host gửi tới host nhận xuyên qua Internet (hiện diện trên **cả host lẫn router**).
1. **Chuyển tiếp (*Forwarding* — Data Plane):** Hành động **cục bộ** tại mỗi router (phần cứng, mức **nanosecond**), chuyển gói tin từ cổng vào sang cổng ra theo **Bảng chuyển tiếp (*Forwarding Table*)**.
2. **Định tuyến (*Routing* — Control Plane):** Hành động **toàn cục** (phần mềm, mức **millisecond**), xác định lộ trình tối ưu từ nguồn tới đích bằng cách:
   - *Truyền thống (Per-router):* Thuật toán định tuyến chạy phân tán bên trong từng router.
   - *SDN (Software-Defined Networking):* Bộ điều khiển từ xa (*Remote Controller*) tính toán và nạp bảng chuyển tiếp xuống các router (*Control Agent*).

### 1.2. Mô hình dịch vụ Internet: *Best-Effort*
So sánh với các mô hình dịch vụ khác:

| Kiến trúc mạng | Mô hình dịch vụ | Băng thông | Mất mát | Thứ tự | Thời gian |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Internet** | **best effort** | Không đảm bảo | Không | Không | Không |
| **ATM** | CBR | Hằng số | Có | Có | Có |
| **ATM** | ABR | Tối thiểu đảm bảo | Không | Có | Không |
| **Internet** | Intserv (RFC 1633) | Có | Có | Có | Có |
| **Internet** | Diffserv (RFC 2475) | Có thể | Có thể | Có thể | Không |

*(Sự đơn giản ở lõi mạng kết hợp TCP thông minh ở biên mạng giúp mô hình Best-Effort chiến thắng toàn cầu.)*

## 2. Kiến trúc Bộ định tuyến (*Router*), Hàng đợi & Lập lịch gói tin

### 2.1. Bốn thành phần của Router & Ba kiến trúc Chuyển mạch (*Switching Fabric*)
4 thành phần: **Input Ports**, **Switch Fabric**, **Output Ports**, và **Routing Processor**.

3 kiến trúc chuyển mạch:
1. **Qua Bộ nhớ (*Memory*):** Copy gói vào RAM qua CPU — tốn **2 lần đi qua bus hệ thống/gói**, chậm.
2. **Qua Bus chung (*Shared Bus*):** Tranh chấp bus (chỉ 1 gói qua bus tại 1 thời điểm).
3. **Mạng chéo (*Crossbar / Multistage Interconnection*):** Chuyển tiếp **song song nhiều gói** cùng lúc; mở rộng lên hàng trăm Tbps (ví dụ Cisco CRS gồm 8 mặt phẳng chuyển mạch).

### 2.2. Longest Prefix Matching & Tắc nghẽn đầu hàng (*HOL Blocking*)
- **Longest Prefix Match:** Khi địa chỉ IP đích khớp nhiều dòng trong bảng chuyển tiếp, router chọn dòng có **tiền tố bit khớp dài nhất** (cài đặt phần cứng siêu tốc bằng **TCAM**).
- **HOL Blocking (tại Input Port):** Gói tin đầu hàng bị chặn do xung đột cổng ra sẽ ngăn cản các gói đứng sau đi lên, dù cổng ra đích của các gói phía sau đang rảnh!

### 2.3. Output Port Queueing, Định cỡ Bộ đệm & Chính sách Loại bỏ (*Drop Policy*)
- Do tốc độ switch fabric $R_{\text{switch}} = N \times R_{\text{line}}$, khi bùng nổ lưu lượng (*burst*), hàng đợi cổng ra bị đầy → **mất gói**.
- **Định cỡ bộ đệm (*Buffer Sizing*):**
  - Quy tắc truyền thống (RFC 3439): $B = \text{RTT} \times C$ *(ví dụ: $\text{RTT} = 0.25\text{ s}, C = 10\text{ Gbps} \Rightarrow B = 2.5\text{ Gbit}$)*.
  - Quy tắc hiện đại ($N$ luồng TCP độc lập): $B = \dfrac{\text{RTT} \times C}{\sqrt{N}}$.
- **Chính sách loại bỏ:**
  - *Tail Drop:* Đợi đầy 100% mới hủy gói mới đến (dễ gây đồng bộ hóa toàn cục TCP).
  - *AQM (Active Queue Management):* Chủ động drop/đánh dấu **ECN** sớm trước khi đầy (thuật toán **RED, PIE, CoDel**).

### 2.4. Bốn thuật toán Lập lịch gói tin (*Packet Scheduling*)

| Thuật toán | Cơ chế cốt lõi | Ưu điểm | Nhược điểm |
| :--- | :--- | :--- | :--- |
| **FCFS / FIFO** | Theo đúng thứ tự đến | Đơn giản nhất | Gói nhỏ (VoIP) bị kẹt sau gói lớn (FTP) |
| **Priority** | Luôn ưu tiên hàng đợi lớp cao | Trễ thấp cho lưu lượng VIP | Có thể gây **"chết đói" (*Starvation*)** lớp thấp |
| **Round Robin (RR)** | Quét vòng luân phiên mỗi lớp 1 gói (*work-conserving*) | Không ai bị chết đói | Không phân biệt trọng số/độ ưu tiên |
| **WFQ** | Chia băng thông theo trọng số: $B_i = \frac{w_i}{\sum w_j} \cdot R$ | Công bằng & đảm bảo băng thông tối thiểu | Phức tạp nhất khi chạy tốc độ cao |

## 3. Giao thức IPv4, Phân mảnh (*Fragmentation*), Subnetting & CIDR

### 3.1. Cấu trúc IPv4 Header (cố định tối thiểu 20 bytes)
- `Version` (4b), `IHL` (4b), `ToS` (8b), `Total Length` (16b, tối đa 65.535 B).
- **Nhóm phân mảnh:** `Identification` (16b), `Flags` (3b: `DF`, `MF`), `Fragment Offset` (13b — **đơn vị 8 bytes**).
- `TTL` (8b — giảm 1 qua mỗi router; về `0` thì hủy và trả **ICMP Time Exceeded**), `Protocol` (8b: **`6` = TCP, `17` = UDP, `1` = ICMP**), `Header Checksum` (16b — **tính lại tại mỗi router** vì TTL đổi).
- `Source IP Address` (32b) và `Destination IP Address` (32b).

### 3.2. Phân mảnh IPv4 (*Fragmentation & Reassembly*)
- **Quy tắc sống còn:** Chỉ **lắp ráp lại tại đích cuối**, KHÔNG lắp ráp ở router trung gian.
- **Ví dụ chuẩn:** Datagram dài **`4000 B`** (20B header + 3980B payload) qua liên kết **`MTU = 1500 B`**:
  - Payload tối đa mỗi mảnh phải chia hết cho `8` và $\le 1500 - 20 = 1480\text{ B}$ → chọn **`1480 B`** ($1480/8 = 185$).
  - **Mảnh 1:** `len = 1500`, `MF = 1`, `offset = 0`.
  - **Mảnh 2:** `len = 1500`, `MF = 1`, `offset = 185`.
  - **Mảnh 3:** `len = 20 + (3980 - 2960) = 1040`, `MF = 0`, `offset = 370`.

### 3.3. Địa chỉ IPv4, Quy tắc "Những hòn đảo", Subnetting & CIDR
- **Địa chỉ IP gắn cho *Giao diện (Interface)***, không phải toàn bộ thiết bị.
- **Đếm số Subnet:** Cắt rời từng interface khỏi mọi host/router → mỗi "hòn đảo" cô lập là **1 subnet**.
- **Dải địa chỉ phân lớp (Classful):** A (`1–126`), B (`128–191`), C (`192–223`), D (`224–239` multicast), E (`240–255`).
- **IP Private (RFC 1918):** `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.
- **CIDR (`a.b.c.d/x`):** Độ dài prefix $x$ tùy ý; **Route Aggregation** gom nhiều subnet con thành 1 tiền tố lớn hơn giúp thu gọn bảng định tuyến toàn cầu (ví dụ 8 tổ chức `/23` từ `.16` đến `.30` gom thành **`200.23.16.0/20`**).
- **Công thức nhanh chia subnet:**
  - Số subnet = $2^s$ (với $s$ là số bit mượn thêm).
  - Số host khả dụng / subnet = **$2^h - 2$** (với $h = 32 - x$ là số bit host; trừ 1 địa chỉ mạng và 1 địa chỉ broadcast).
  - Bước nhảy (*block size*) ở octet đang xét = $2^{8 - k}$ (với $k$ bit mạng trong octet đó).

## 4. DHCP, NAT, IPv6, Tunneling & OpenFlow (SDN Data Plane)

### 4.1. DHCP — Quy trình 4 bước **D-O-R-A** (UDP port 67/68)
Cấp phát tự động **4 thông số**: IP Address (kèm *lease time*), Subnet Mask, Default Gateway, DNS Server.
1. **D**iscover (Client broadcast `0.0.0.0 → 255.255.255.255`).
2. **O**ffer (Server đề xuất 1 IP).
3. **R**equest (Client broadcast xác nhận chọn IP).
4. **A**ck (Server xác nhận chốt cấp phát).

### 4.2. NAT (*Network Address Translation*)
- Cho phép cả mạng LAN dùng chung **1 địa chỉ IP Public** nhờ bảng ánh xạ `(WAN IP, WAN Port) ↔ (LAN IP, LAN Port)`.
- **Tranh cãi kiến trúc:** Vi phạm nguyên lý phân tầng (*End-to-End argument*) vì thiết bị tầng 3 lại can thiệp sửa Port tầng 4, đồng thời gây khó khăn cho các kết nối P2P từ ngoài gọi vào trong (cần port forwarding / hole punching).

### 4.3. So sánh IPv4 vs. IPv6 & Cơ chế Tunneling

| Tiêu chí | IPv4 | IPv6 |
| :--- | :--- | :--- |
| **Kích thước địa chỉ** | 32-bit ($\sim 4$ tỷ) | **128-bit** ($3.4 \times 10^{38}$) |
| **Header** | Biến đổi **20–60 bytes** | **Cố định 40 bytes** |
| **Phân mảnh tại Router** | Có | **Không** (chỉ tại Host gửi) |
| **Header Checksum** | Có (tính lại mỗi hop) | **Bỏ hoàn toàn** |
| **Broadcast** | Có | **Bỏ** (thay bằng Multicast) |

- **IPv6 Header:** Có thêm trường mới **`Flow Label` (20-bit)** để nhận diện luồng cần ưu tiên; **`Hop Limit`** thay TTL; **`Next Header`** thay Protocol/trỏ extension header.
- **Quy tắc rút gọn IPv6:** Bỏ số `0` đầu mỗi nhóm 16-bit; ký hiệu **`::`** thay thế chuỗi nhóm `0000` liên tiếp **tối đa 1 lần duy nhất**.
- **Tunneling:** Đóng gói toàn bộ IPv6 datagram vào phần **payload của IPv4 datagram** khi đi qua vùng lõi IPv4.

### 4.4. Chuyển tiếp tổng quát (*Generalized Forwarding*) & OpenFlow
- Thay vì chỉ khớp IP đích, bảng luồng **OpenFlow** gồm 3 phần: **`Match` | `Action` | `Stats`**.
- **Match:** Khớp kết hợp tới 12 trường từ L2 đến L4 (`Ingress Port`, `MAC`, `Eth Type`, `VLAN ID/Pri`, `IP Src/Dst/Proto/ToS`, `TCP/UDP Ports`). *(Không match `TTL`, `datagram length`, `header checksum`!)*
- **Action:** `Forward`, `Drop`, `Modify header`, `Send to Controller`.
- **Stats:** Bộ đếm gói tin & byte phục vụ Load Balancing / phát hiện DDoS.
- → Một thiết bị OpenFlow có thể đóng vai trò **Router, Switch, Firewall, hoặc NAT** tùy luật nạp vào!

## 5. Thuật toán Định tuyến: Link State (Dijkstra) vs. Distance Vector (Bellman-Ford)

### 5.1. Thuật toán Distance Vector (Bellman-Ford)
- Mỗi nút $x$ cập nhật khoảng cách tới mọi đích $y$ chỉ dựa trên **vector khoảng cách từ các lân cận trực tiếp $v$**:
  $$D_x(y) = \min_v \left\{\, c(x, v) + D_v(y) \,\right\}$$
- Chỉ thông báo cho lân cận **khi vector của mình thay đổi** (vòng lặp bất đồng bộ *Wait → Recompute → Notify*).
- **Hiện tượng Đếm đến vô cùng (*Count-to-Infinity*):** Tin xấu (đứt link) lan chậm gây vòng lặp định tuyến. Giảm thiểu bằng **Poisoned Reverse** (*nếu Z đi qua Y để tới X, Z báo ngược lại cho Y rằng $D_Z(X) = \infty$*).

### 5.2. So sánh Link State vs. Distance Vector

| Tiêu chí | Link State (LS — Dijkstra / OSPF) | Distance Vector (DV — Bellman-Ford / RIP) |
| :--- | :--- | :--- |
| **Độ phức tạp thông điệp** | Cao — Flood $O(|N||E|)$ tới toàn mạng | Thấp — chỉ gửi cho hàng xóm trực tiếp |
| **Tốc độ hội tụ** | **Nhanh** ($O(n^2)$ tính toán, có thể dao động) | **Chậm** (nguy cơ *routing loops / count-to-infinity*) |
| **Độ bền / Cô lập lỗi** | Mạnh — lỗi 1 nút ít lan rộng | Yếu — 1 nút tính sai dễ lan sai khắp mạng |

## 6. Định tuyến phân cấp: AS, OSPF vs. BGP, Broadcast RPF & Anycast

### 6.1. Hệ tự trị (*Autonomous System — AS*) & Giao thức nội miền OSPF
Để giải quyết bùng nổ bảng định tuyến và quyền tự trị (**Autonomy**), Internet chia thành các **AS**.
- **RIP (Intra-AS):** Dùng *Distance Vector*, tối đa **15 hops** (`16` = vô cực).
- **OSPF (*Open Shortest Path First* — Intra-AS):**
  - Chạy trực tiếp trên **IP (Protocol 89)**, thuật toán **Link State (Dijkstra)**, tự tìm hàng xóm bằng bản tin **`Hello`**, bỏ qua LSA trùng sequence number.
  - Hỗ trợ **MD5 authentication**, **Equal-cost multipath**, và **phân cấp Area** (**Area 0 = Backbone**, các *Area Border Routers* tổng hợp tuyến giữa các Area để cô lập sự cố *link-flap*).

### 6.2. BGP (*Border Gateway Protocol* — Inter-AS)
- *"Chất keo"* kết nối Internet, giao thức **Path-Vector** chạy trên **TCP cổng 179**.
- **Hai phiên BGP:**
  - **`eBGP` (External):** Giữa các gateway router thuộc **2 AS khác nhau** để học tiền tố khả dụng (*reachability*).
  - **`iBGP` (Internal):** Lan truyền thông tin đó cho các router bên trong **cùng 1 AS**.
- **Thuộc tính chính:**
  - **`AS-PATH`:** Chuỗi các AS mà quảng bá đã đi qua — dùng để **chống lặp** (nếu thấy AS của chính mình trong list → hủy ngay!).
  - **`NEXT-HOP`:** IP giao diện router ở AS kế cận.
- **Phễu chọn tuyến BGP (*Route-Selection Funnel*):**
  1. **Local Preference** cao nhất (chính sách kinh doanh của quản trị viên).
  2. **`AS-PATH`** ngắn nhất.
  3. **Hot Potato Routing (*"Củ khoai tây nóng"*):** Chọn gateway thoát ra ngoài có chi phí **nội bộ (OSPF) thấp nhất** (đẩy gói rời khỏi AS mình càng nhanh càng tốt!).
  4. BGP Router ID nhỏ nhất (*tie-breaker*).
- **Chính sách (*Policy*):** *"Không có khách hàng = Không chuyển tiếp"* (*No customer, no transit*) — ISP B không quảng bá tuyến của đối tác peering A sang cho đối tác peering C để tránh cõng lưu lượng miễn phí.

| Tiêu chí | OSPF | BGP |
| :--- | :--- | :--- |
| **Phạm vi** | Nội miền (*Intra-AS*) | Liên miền (*Inter-AS*) |
| **Mục tiêu tối thượng** | Hiệu năng / Đường đi ngắn nhất | **Chính sách kinh doanh (*Policy*)** |
| **Cơ chế** | Link-State / Dijkstra (IP 89) | Path-Vector (TCP 179) |
| **Mô hình tin cậy** | Tin cậy cao (cùng tổ chức) | Zero-trust (giữa các nhà mạng) |

### 6.3. Broadcast RPF & IP Anycast
- **Reverse Path Forwarding (RPF):** Chỉ forward gói broadcast nếu nó đến từ đúng liên kết ngắn nhất ngược về nguồn → chặn bão broadcast từ $O(n^2)$ xuống $O(n)$.
- **IP Anycast (dùng trong CDN / DNS Root):** Gán **cùng 1 địa chỉ IP** cho nhiều cụm server khắp thế giới và quảng bá bằng BGP → gói tin người dùng tự rơi vào cụm server *gần nhất* theo bảng định tuyến.

## 7. SDN Control Plane, ICMP & Quản trị mạng (SNMP, NETCONF/YANG)

### 7.1. Kiến trúc SDN 3 tầng & NFV
1. **Tầng 1 (SDN-controlled Switches):** Mặt phẳng dữ liệu, thực thi luật `Match + Action`.
2. **Tầng 2 (SDN Controller / Network OS):** Duy trì góc nhìn toàn cục (*Global View* — ví dụ **ONOS, OpenDaylight, Google ORION/B4** nâng hiệu suất băng thông WAN từ `30–40%` lên gần `100%`). Giao tiếp xuống dưới qua **Southbound API** (*OpenFlow, NETCONF*) và lên trên qua **Northbound API** (*RESTful*).
3. **Tầng 3 (Network-Control Apps):** Các ứng dụng định tuyến, tường lửa, cân bằng tải độc lập nhà cung cấp.
- **NFV (*Network Functions Virtualization*):** Thay thế phần cứng chuyên dụng đắt tiền (NAT, Firewall, Load Balancer, DPI) bằng phần mềm chạy trên server thông dụng.

### 7.2. ICMP (*Internet Control Message Protocol* — RFC 792)
- Đóng gói bên trong **IP Datagram** để báo lỗi và chẩn đoán mạng. Các mã quan trọng:
  - `Type 8 / Code 0`: **Echo Request** (`ping`).
  - `Type 0 / Code 0`: **Echo Reply** (`ping`).
  - `Type 3 / Code 0–7`: **Destination Unreachable** (Code `0`: network, `1`: host, `2`: protocol, `3`: port).
  - `Type 11 / Code 0`: **TTL Expired** (dùng trong **`traceroute`**).
  - `Type 12 / Code 0`: Bad IP Header.

### 7.3. Quản trị mạng: SNMP/MIB vs. NETCONF/YANG
4 trụ cột khung quản trị: **Managing Server (NOC)**, **Managed Device & Agent**, **Data** (*Configuration / Operational / Statistics*), và **Protocol**.

| Tiêu chí | SNMP / MIB (Cũ) | NETCONF (RFC 6241) / YANG (RFC 6020) |
| :--- | :--- | :--- |
| **Mục tiêu trọng tâm** | **Giám sát (*Monitoring*)** | **Cấu hình tự động (*Configuration*)** toàn mạng |
| **Mô hình hoạt động** | *Polling* (`Get/Set/GetNext/GetBulk`) & *Push* (`Trap`) | **RPC** (`<get-config>`, `<edit-config>`, `<lock>/<unlock>`) |
| **Định dạng dữ liệu** | SMI / ASN.1 (mỗi module có OID dạng `1.3.6.1...`) | **YANG Data Model** sinh tài liệu **XML** chặt chẽ |
| **Giao vận & Bảo mật** | **UDP** (không đảm bảo, mặc định kém an toàn) | **SSH / TLS trên nền TCP** (an toàn, tin cậy) |
| **Giao dịch đa thiết bị** | Không hỗ trợ (cấu hình từng máy) | **Hỗ trợ *Atomic Commit* & Rollback** toàn mạng |

## 8. Hướng dẫn giải chi tiết các dạng bài tập tính toán IP (dạng nhị phân)

### 8.1. Bảng đổi nhanh Nhị phân 8-bit & Subnet Mask chuẩn
Mỗi octet IPv4 gồm **8 bit** theo trọng số giảm dần: `128 | 64 | 32 | 16 | 8 | 4 | 2 | 1`.

| Prefix | Subnet Mask (thập phân) | Octet thay đổi (nhị phân) | Số bit host ($h$) | Bước nhảy | Tổng IP ($2^h$) | Host khả dụng ($2^h - 2$) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `/24` | `255.255.255.0` | `00000000` (octet 4) | 8 | 256 (1 ở oct 3) | 256 | 254 |
| `/25` | `255.255.255.128` | `1\|0000000` | 7 | 128 | 128 | 126 |
| `/26` | `255.255.255.192` | `11\|000000` | 6 | 64 | 64 | 62 |
| `/27` | `255.255.255.224` | `111\|00000` | 5 | 32 | 32 | 30 |
| `/28` | `255.255.255.240` | `1111\|0000` | 4 | 16 | 16 | 14 |
| `/29` | `255.255.255.248` | `11111\|000` | 3 | 8 | 8 | 6 |
| `/30` | `255.255.255.252` | `111111\|00` | 2 | 4 | 4 | 2 |

> Mẹo nhớ nhanh số thập phân của bit mạng: `128`, `192` (128+64), `224` (+32), `240` (+16), `248` (+8), `252` (+4), `254` (+2), `255` (+1).

### 8.2. Dạng 1: Phân lớp IPv4 (*Classful*) theo các bit đầu
Đổi **octet thứ nhất** sang nhị phân 8-bit rồi nhìn các bit cao nhất bên trái:

| Lớp | Bit đầu cố định | Khoảng Octet 1 | Mask mặc định (CIDR) | Dải Private / Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| **A** | `0`xxxxxxx | `1–126` | `255.0.0.0` (`/8`) | `10.0.0.0/8` (`127.0.0.0/8` là Loopback) |
| **B** | `10`xxxxxx | `128–191` | `255.255.0.0` (`/16`) | `172.16.0.0/12` (`172.16`–`172.31`) |
| **C** | `110`xxxxx | `192–223` | `255.255.255.0` (`/24`) | `192.168.0.0/16` |
| **D** | `1110`xxxx | `224–239` | Multicast | Không gán cho host |
| **E** | `1111`xxxx | `240–255` | Dự phòng / nghiên cứu | Không gán cho host |

- **Ví dụ:** `135.20.44.99` → octet 1 là `135 = 128 + 7 = 10000111₂`. Hai bit đầu là **`10`** → **Lớp B** (`/16`), giữ nguyên 16 bit đầu: Network ID mặc định = `135.20.0.0`.
- **Ví dụ bẫy:** `172.32.5.1` → octet 2 là `32 = 00100000₂`, vượt khỏi dải Private lớp B `172.16`–`172.31` (`00010000₂`–`00011111₂`) → **Public lớp B**.

### 8.3. Dạng 2: Chia mạng con (*Subnetting / CIDR*) & Chia Subnet theo số Interfaces (giải bằng nhị phân)
**Quy trình 4 bước chuẩn:**
1. **Tìm số bit host $h$:** giải bất phương trình $2^h - 2 \ge N$ (trừ 2 địa chỉ: phần host toàn `0` là **Network ID**, phần host toàn `1` là **Broadcast ID**).
2. **Tính prefix mới:** $p = 32 - h$ → viết **Subnet Mask** dạng nhị phân gồm $p$ bit `1` bên trái, $h$ bit `0` bên phải.
3. **Kiểm tra Network ID bằng phép `AND` nhị phân:** đặt vạch `|` ngay sau bit thứ $p$. Một địa chỉ chỉ là **Network ID hợp lệ** khi **tất cả $h$ bit sau vạch `|` đều bằng `0`**.
4. **Kiểm tra nằm trong prefix cha:** toàn bộ các bit trong phần prefix cha phải **giống hệt** prefix cha.

**Ví dụ mẫu 1:** *Cần chia subnet trong `223.1.17.0/24` đủ hỗ trợ **90 interfaces**.*
- $h = 6 \Rightarrow 2^6 - 2 = 62 < 90$ (thiếu); chọn **$h = 7$** $\Rightarrow 2^7 - 2 = 126 \ge 90$.
- Prefix mới: $32 - 7 = /25$ → Mask = `11111111.11111111.11111111.1|0000000`.
```text
Prefix cha /24 : 11011111.00000001.00010001 | 00000000   (223.1.17.0/24)
Subnet hop le 1: 11011111.00000001.00010001.0 | 0000000  (223.1.17.0/25)
Subnet hop le 2: 11011111.00000001.00010001.1 | 0000000  (223.1.17.128/25)
Dap an nhieu   : 11011111.00000001.00010001.0 | 1000000  (223.1.17.64/25 -> sai vi sau '|' co bit 1!)
```

**Ví dụ mẫu 2 (bẫy biên):** *Chia subnet trong `192.168.45.0/24` đủ **31 interfaces**.*
- Đừng nhầm với `30`! Với $h = 5 \Rightarrow 2^5 - 2 = 30 < 31$ (thiếu đúng 1 host), bắt buộc nâng lên **$h = 6$** ($2^6 - 2 = 62$, prefix `/26`).
- Sau vạch `|` của `/26` phải có **6 bit `0` liên tiếp**:
```text
192.168.45.192/26 : 11000000.10101000.00101101.11 | 000000  -> DUNG (6 bit host = 0)
192.168.45.96/26  : 11000000.10101000.00101101.01 | 100000  -> SAI (bit host con so 1)
```

### 8.4. Dạng 3: Gộp tuyến (*Route Aggregation*) & Longest Prefix Match bằng nhị phân
**Quy trình 3 bước:**
1. Viết nhị phân các prefix tại các **octet khác nhau**, gióng thẳng cột theo từng bit.
2. Quét từ trái sang phải để tìm **đoạn bit chung dài nhất (LCP)** có độ dài $k$.
3. Đặt tất cả các bit từ vị trí $k+1$ đến $32$ bằng `0` → thu được **Supernet** `/k`.

**Ví dụ mẫu:** Gộp 4 mạng `200.23.16.0/22`, `200.23.20.0/22`, `200.23.24.0/22`, `200.23.28.0/22` (2 octet đầu giống hệt, xét octet 3):
```text
16 = 0001 | 0000
20 = 0001 | 0100
24 = 0001 | 1000
28 = 0001 | 1100
------------------
LCP = 8 + 8 + 4 = 20 bit chung -> 200.23.16.0/20 (octet 3 = 00010000 = 16)
```
- **Lưu ý Longest Prefix Match (LPM):** Khi bảng định tuyến có cả `200.23.16.0/20` và `200.23.16.0/22` cùng khớp với IP đích, Router luôn chọn prefix **dài hơn** (`/22` khớp 22 bit > `/20` khớp 20 bit).

### 8.5. Dạng 4: Mạch ảo (*Virtual Circuit*) — Hướng dẫn giải từng bước

#### 1. Ba chức năng & ba pha hoạt động
- **3 chức năng cốt lõi của mạng VC:** `call setup` (thiết lập cuộc gọi/mạch ảo), `forwarding` (chuyển tiếp), và `routing` (định tuyến).
- **Thứ tự đúng 3 pha:** **Thiết lập mạch ảo (*Setup*) → Truyền dữ liệu (*Data Transfer*) → Giải phóng mạch ảo (*Teardown*)**.

#### 2. Bảng chuyển tiếp VC (4 cột) & Quy tắc đổi nhãn (*VC Number Translation*)
- Mỗi dòng (*entry*) trong bảng chuyển tiếp của Router VC gồm **4 thành phần**:

| Cổng vào (*In Intf*) | Nhãn VC vào (*In VC#*) | Cổng ra (*Out Intf*) | Nhãn VC ra (*Out VC#*) |
| :---: | :---: | :---: | :---: |
| `1` | `12` | `3` | `22` |
| `2` | `13` | `4` | `22` |

- **Tại sao đổi nhãn VC ở từng chặng (*VC translation*)?** Giúp **giảm độ dài trường VC** trong header gói tin và cho phép mỗi router **tự cấp phát số VC cục bộ** trên từng liên kết (không phải đồng bộ 1 số duy nhất trên toàn mạng).
- **2 quy tắc vàng chống trùng nhãn (rất hay ra bẫy!):**
  1. **Cùng 1 đường truyền (cùng cổng vào hoặc cùng cổng ra):** Hai mạch ảo **BẮT BUỘC khác nhãn VC** để router phân biệt được gói nào thuộc VC nào.
  2. **Khác cổng vào, gộp chung 1 cổng ra:** Được phép có **cùng nhãn VC vào** (ví dụ: từ B vào cổng `1` với `VC=35`, từ C vào cổng `2` với `VC=35`), **nhưng** khi đẩy chung ra cổng `3` (về phía `H3`) thì **bắt buộc đổi sang 2 nhãn VC ra khác nhau**.

#### 3. Quy trình 4 bước giải bài sơ đồ hình thoi `A, B, C, D` (`H1, H2, H3`)
1. **Bước 1 — Xác định đường đi & chiều truyền:**
   - Theo dõi đúng chuỗi đỉnh (ví dụ `H1 → A → B → D → H3` hoặc `H2 → A → C → D → H3`).
   - **Cẩn thận bẫy chiều ngược:** Nếu gói phản hồi đi từ `H3 → D → B → A → H1`, phải **đảo ngược cặp `(Cổng vào ↔ Cổng ra)`** (tại `A`: chiều đi là `1 → 3`, chiều về là `3 → 1`).
2. **Bước 2 — Đọc đúng số cổng gắn sát từng đỉnh Router:**
   - Ví dụ chuẩn trên sơ đồ hình thoi kinh điển (`diamond_abcd.png`):
     - `A`: cổng `1` nối `H1`, cổng `2` nối `H2`, cổng `3` nối `B`, cổng `4` nối `C`.
     - `B`: cổng `1` nối `A`, cổng `2` nối `D`.
     - `C`: cổng `1` nối `A`, cổng `2` nối `D`.
     - `D`: cổng `1` nối `B`, cổng `2` nối `C`, cổng `3` nối `H3`.
   - Bảng chuyển tiếp chiều đi (`H1 → B → D → H3` và `H2 → C → D → H3`):
     - **Router A:** `(In=1, VC=12 → Out=3, VC=22)` và `(In=2, VC=13 → Out=4, VC=22)`.
     - **Router B:** `(In=1, VC=22 → Out=2, VC=35)`.
     - **Router D:** `(In=1, VC=35 → Out=3, VC=50)` và `(In=2, VC=35 → Out=3, VC=60)` *(đổi 2 nhãn VC ra khác nhau vì cùng ra cổng `3`!)*.
3. **Bước 3 — Tra bảng khi gói tin đến:**
   - Khớp đúng **cả cặp `(Cổng vào, In VC#)`** → **thay nhãn** bằng `Out VC#` → đẩy ra đúng cổng `Out Intf`.
   - Ví dụ: bảng Router B có `(In=1, VC=22 → Out=2, VC=35)` và `(In=1, VC=18 → Out=2, VC=40)`. Gói vào cổng `1` mang `VC=18` → **ra cổng `2` với `VC=40`**.
4. **Bước 4 — Đánh giá trạng thái (*state*) & sự cố đứt đường:**
   - **Mọi router trên đường đi** (kể cả router lõi B, C — không chỉ router biên A, D) đều phải lưu **1 dòng trạng thái cho mỗi VC đi qua**.
   - Nếu hỏng cổng `3` của Router A (nối B): các mạch ảo qua nhánh trên bị **gián đoạn** → phải **chạy lại pha Setup** để lập mạch ảo mới qua nhánh dưới (cổng `4` → C → D → H3).
   - Trên sơ đồ hình thoi `A, B, C, D` chỉ có **2 đường đi đơn giản** (không lặp đỉnh) từ `H1` tới `H3`: `H1–A–B–D–H3` và `H1–A–C–D–H3`.

#### 4. Phân biệt Virtual Circuit vs. Datagram (giải thích bẫy đề thi!)
| Tiêu chí | Mạng Virtual Circuit (VC) | Mạng Datagram (IP Internet) |
| :--- | :--- | :--- |
| **Thông tin tra bảng** | **`(Cổng vào, Nhãn VC)`** | **Chỉ IP đích** |
| **Tách 2 luồng `H1→H3` & `H2→H3` ra 2 nhánh tại Router A** | **ĐƯỢC** (khác cổng vào / nhãn VC) | **KHÔNG** (cùng IP đích `H3` → ra chung 1 cổng!) |
| **Trạng thái tại Router** | Phải lưu 1 dòng cho mỗi VC | Không lưu trạng thái từng kết nối |
| **QoS & chịu lỗi** | Đảm bảo **QoS tốt hơn**; đứt link phải *setup* lại | Linh hoạt khi router hỏng; *best-effort* |

### 8.6. Dạng 5: Địa chỉ IPv6
- **Địa chỉ IPv6 (128 bit = 8 nhóm × 16 bit hex):**
  - Bỏ các số `0` đứng đầu mỗi nhóm (`0db8` → `db8`).
  - Thay **một lần duy nhất** chuỗi dài nhất các nhóm `0000` liên tiếp bằng `::`.
  - Tiền tố quan trọng: `fe80::/10` (Link-Local), `::1/128` (Loopback), `ff00::/8` (Multicast), `2000::/3` (Global Unicast).

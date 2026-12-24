# Chương 6: Mạng Không dây & Mạng Di động (*Wireless & Mobile Networks*)

> Giáo trình ôn tập chi tiết theo toàn bộ 42 slide `ChuongVI.pdf` học phần **CO3093 - Mạng máy tính** (ĐH Bách Khoa — ĐHQG-HCM).

## 1. Phân biệt Không dây (*Wireless*) và Di động (*Mobility*) & Đặc tính sóng vô tuyến

### 1.1. Hai khái niệm độc lập
- **Mạng Không dây (*Wireless*):** Tập trung ở **Tầng Vật lý (L1) & Tầng Liên kết (L2)** (sóng vô tuyến, Wi-Fi 802.11, CDMA, 4G/5G). Thiết bị có thể đứng yên tại một AP.
- **Mạng Di động (*Mobility*):** Tập trung ở **Tầng Mạng (L3)** (chuyển vùng, giữ nguyên kết nối TCP khi di chuyển qua nhiều trạm gốc / subnet khác nhau).

### 1.2. Ba thành phần cốt lõi & Hai chế độ hoạt động
- **Thành phần:** (1) *Wireless Hosts* (điện thoại, laptop, IoT), (2) *Base Station / AP* (kết nối vào mạng có dây), (3) *Wireless Link*.
- **Infrastructure Mode:** Thiết bị giao tiếp qua trạm gốc (AP / trạm 4G/5G).
- **Ad-hoc Mode:** Thiết bị giao tiếp trực tiếp với nhau không cần trạm gốc.

### 1.3. Ba hiện tượng vật lý đặc trưng của sóng vô tuyến
1. **Suy hao tín hiệu (*Path Loss*):** Cường độ tín hiệu giảm dần theo khoảng cách và vật cản (tốc độ dữ liệu giảm theo khoảng cách — **không** phải hằng số!).
2. **Nhiễu giao thoa (*Interference*):** Các nguồn cùng dải tần (ví dụ 2.4 GHz: Wi-Fi, Bluetooth, lò vi sóng) gây nhiễu lẫn nhau.
3. **Truyền đa đường (*Multipath Propagation*):** Sóng phản xạ qua tường/vật thể đến đích tại nhiều thời điểm lệch nhau gây méo tín hiệu.

### 1.4. Đánh đổi SNR vs. BER & Vấn đề Trạm ẩn (*Hidden Terminal*)
- **SNR (*Signal-to-Noise Ratio*) vs. BER (*Bit Error Rate*):** Tốc độ điều chế càng cao (`QPSK` → `16-QAM` → `64-QAM` → `256-QAM`) càng đòi hỏi **SNR cao** để giữ cùng mức BER thấp. Khi thiết bị đi xa AP (SNR giảm), nó tự động **hạ tốc độ điều chế (*Rate Adaptation*)**.
- **Bài toán Trạm ẩn (*Hidden Terminal*):** A và C cùng nằm trong vùng phủ sóng của B nhưng A và C **không nghe thấy nhau** → cùng phát tới B gây đụng độ tại B mà không tự biết.

## 2. Đa truy cập phân chia theo mã — CDMA (*Code Division Multiple Access*)

Mỗi người dùng truyền **đồng thời trên toàn bộ băng tần và thời gian**, phân biệt nhau bằng một **mã chip (*chipping code*)** trực giao độ dài $M$ ($c_m \in \{-1, +1\}$).

### 2.1. Công thức & Ví dụ số từng bước (từ slide 9–11)
- **Mã hóa tại nguồn:** $Z_{i,m} = d_i \times c_{i,m}$ (với bit dữ liệu $d_i \in \{-1, +1\}$).
  - Nguồn 1: $d_1 = 1$, $c_1 = [1, 1, 1, -1, 1, -1, -1, -1]$ → $Z_1 = [1, 1, 1, -1, 1, -1, -1, -1]$.
  - Giả sử nguồn 2 phát: $Z_2 = [1, -1, 1, 1, 1, -1, 1, 1]$.
- **Trộn trên kênh truyền:** Tín hiệu cộng gộp trong không gian:
  $$Z^* = Z_1 + Z_2 = [2, 0, 2, 0, 2, -2, 0, 0]$$
- **Giải mã tại đích (khôi phục bit $d_1$):**
  $$d_1 = \frac{1}{M} \sum_{m=1}^{M} Z^*_m \cdot c_{1,m}$$
  - Nhân từng phần tử $Z^*$ với $c_1$: $[2, 0, 2, 0, 2, 2, 0, 0]$.
  - Tổng = $2+0+2+0+2+2+0+0 = 8$.
  - Chia cho $M = 8$: $d_1 = \dfrac{8}{8} = \mathbf{1}$!

> **Lưu ý Giảng viên BK:** Điều kiện vật lý để giải mã CDMA chính xác tuyệt đối là các mã phải **trực giao** ($\sum c_{i,m} c_{j,m} = 0$ khi $i \neq j$), các tín hiệu phải **đồng bộ** và có công suất thu tương đương tại trạm gốc (tránh hiệu ứng *near-far*).

## 3. Wi-Fi (IEEE 802.11) & Giao thức CSMA/CA

### 3.1. Các chuẩn Wi-Fi phổ biến & Kênh không chồng lấn

| Chuẩn | Băng tần | Tốc độ tối đa | Giao thức MAC |
| :--- | :--- | :--- | :--- |
| **802.11b** | 2.4 GHz | 11 Mbps | CSMA/CA |
| **802.11g** | 2.4 GHz | 54 Mbps | CSMA/CA |
| **802.11n** | 2.4 / 5 GHz | 600 Mbps | CSMA/CA |
| **802.11ac** | 5 GHz | ~3.5 Gbps | CSMA/CA |

- Trên băng tần 2.4 GHz (11 kênh), chỉ có **3 kênh hoàn toàn không chồng lấn: Kênh 1, Kênh 6, Kênh 11**.
- **Khám phá AP:**
  - *Passive Scanning:* AP định kỳ phát **Beacon frame** (SSID, MAC); thiết bị lắng nghe rồi gửi *Association Request*.
  - *Active Scanning:* Thiết bị phát **Probe Request**; AP đáp *Probe Response*.

### 3.2. Tại sao Wi-Fi KHÔNG dùng CSMA/CD mà dùng CSMA/CA?
1. **Lấn át công suất:** Tín hiệu phát tại ăng-ten mạnh hơn hàng triệu lần tín hiệu thu về → không thể vừa phát vừa nghe phát hiện đụng độ.
2. **Trạm ẩn (*Hidden Terminal*):** A và C không nghe thấy nhau nên không biết có đụng độ tại AP.

### 3.3. Quy trình CSMA/CA & Cơ chế RTS/CTS
1. Lắng nghe kênh: nếu rảnh suốt khoảng **DIFS** → truyền toàn bộ frame ngay.
2. Nếu bận → chọn **Random Backoff** (chỉ đếm ngược khi kênh rảnh, đóng băng khi bận); đếm về `0` thì truyền.
3. Bên nhận gửi **ACK** sau khoảng ngắn **SIFS** để xác nhận nhận đúng (bắt buộc vì bên gửi không tự phát hiện đụng độ).
4. **RTS/CTS (tránh đụng độ khung dữ liệu lớn):** Trạm gửi A gửi gói nhỏ **RTS** → AP phát **CTS** tới cả A lẫn trạm ẩn C → C tạm dừng phát (*Defer Access*) → A truyền **DATA** an toàn → AP trả **ACK**.

### 3.4. Khung IEEE 802.11 & 4 trường Địa chỉ MAC
Khung 802.11 có tối đa **4 trường địa chỉ MAC** (`Address 1`, `2`, `3`, `4`):
- **Address 1:** MAC của trạm nhận trực tiếp (ví dụ AP).
- **Address 2:** MAC của trạm gửi trực tiếp (ví dụ Host không dây).
- **Address 3:** MAC của thiết bị ở đầu bên kia AP (ví dụ Router kết nối Internet — vì AP hoạt động như Bridge ở L2).
- **Address 4:** Chỉ dùng trong mạng **Ad-hoc / Mesh**.

### 3.5. So sánh Bluetooth vs. Wi-Fi vs. Cellular 4G/5G

| Tiêu chí | Bluetooth (802.15.1) | Wi-Fi (802.11) | Cellular 4G/5G |
| :--- | :--- | :--- | :--- |
| **Tầm phủ sóng** | `< 10 m` (PAN) | `10 – 100 m` (LAN) | Hàng chục km (WAN) |
| **Tốc độ** | `~2 Mbps` | Hàng trăm Mbps – Gbps | Hàng chục Mbps – nhiều Gbps |
| **Quản lý kênh** | Băng tần ISM, nhảy tần | Băng tần ISM, CSMA/CA | Băng tần bản quyền, OFDMA/CDMA |

## 4. Mạng Di động (4G/5G) & Tính Di động (*Mobility* / Mobile IP)

### 4.1. Kiến trúc 4G LTE (All-IP) & Bước nhảy 5G
- **4G LTE** thuần IP (chuyển mạch gói cho cả thoại & dữ liệu), tách biệt rõ:
  - **Control Plane:** **MME** (quản lý di động, xác thực, điều phối đường hầm) + **HSS** (CSDL thuê bao, lưu **IMSI**).
  - **Data Plane:** **eNode-B** ↔ **S-GW** ↔ **P-GW** ↔ Internet qua đường hầm **GTP-U**.
- **Handover (chuyển giao trạm gốc):** S-GW đóng vai trò **Anchor point**; MME bẻ nhánh đường hầm sang trạm gốc đích (*make-before-break*) giúp kết nối TCP không đứt.
- **5G (4 trụ cột):** Tốc độ $10\text{–}20\text{ Gbps}$, trễ $< 1\text{ ms}$, mật độ $1\text{ triệu thiết bị/km}^2$ nhờ **mmWave (24–300 GHz)**, **Massive MIMO**, **Beamforming**, và **MEC (Edge Computing)**.

### 4.2. Bài toán Mobile IP: Tách biệt Định danh & Định vị
- **Vấn đề:** Đổi IP khi di chuyển làm đứt kết nối TCP.
- **Giải pháp:** Giữ cố định **IP Thường trú (*Permanent IP* — Định danh)**, cấp tạm thời **Care-of Address (*COA* — Định vị)** tại mạng khách (*Visited Network*).
- **So sánh Định tuyến Gián tiếp vs. Định tuyến Trực tiếp:**

| Tiêu chí | Định tuyến Gián tiếp (*Indirect Routing*) | Định tuyến Trực tiếp (*Direct Routing*) |
| :--- | :--- | :--- |
| **Đường đi** | `Correspondent → HA → FA → Mobile` | `Correspondent` hỏi `HA` lấy `COA` → gửi thẳng `FA → Mobile` |
| **Ưu điểm** | **Trong suốt với bên gửi** (không cần sửa Internet) | Loại bỏ *Triangle Routing*, giảm độ trễ |
| **Nhược điểm** | **Định tuyến tam giác (*Triangle Routing*)** gây trễ | Phải nâng cấp mọi máy chủ gửi; phức tạp khi chuyển vùng (*chaining FA*) |

- **Thực tế:** Cả **Mobile IP (IP-in-IP Tunneling)** lẫn **4G/5G (GTP-U Tunneling)** đều mặc định chọn **Định tuyến Gián tiếp** để không bắt toàn bộ Internet phải thay đổi!

| Chức năng | 4G/5G | Mobile IP |
| :--- | :--- | :--- |
| **Định danh** | IMSI (trong SIM) | Permanent IP |
| **Quản lý mạng nhà** | HSS | Home Agent (HA) |
| **Quản lý mạng khách** | MME | Foreign Agent (FA) |
| **Cơ chế hầm dữ liệu** | GTP-U (qua S-GW / P-GW) | IP-in-IP Tunneling |

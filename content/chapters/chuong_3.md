# Chương 3: Tầng Vận chuyển (*Transport Layer*)

> Giáo trình ôn tập chi tiết theo toàn bộ 47 slide `ChuongIII.pdf` học phần **CO3093 - Mạng máy tính** (ĐH Bách Khoa — ĐHQG-HCM).

## 1. Vai trò Tầng Vận chuyển, Đa hợp (Multiplexing) & Phân giải đa hợp (Demultiplexing)

### 1.1. Giao tiếp tiến trình → tiến trình (*Process-to-Process*)
- Tầng Mạng (IP) chịu trách nhiệm giao tiếp **host-to-host** (giữa hai máy tính).
- Tầng Vận chuyển (TCP/UDP) cung cấp giao tiếp logic **process-to-process** (giữa hai tiến trình ứng dụng).
- **Chỉ chạy tại hệ thống đầu cuối (*End systems*)**, **KHÔNG** chạy trên các Router ở lõi mạng.
- **Ẩn dụ Nhà Ann & Nhà Bill:** Ngôi nhà = *Host*; 12 đứa trẻ = *Processes*; Thư = *Messages*; Dịch vụ bưu điện = *Tầng Mạng*; Ann & Bill phân phát thư đúng tay từng đứa trẻ = *Tầng Vận chuyển*.
- **Hai dịch vụ KHÔNG được đảm bảo bởi cả TCP lẫn UDP:** Độ trễ tối thiểu (*delay guarantee*) và Băng thông tối thiểu (*bandwidth guarantee*).

### 1.2. Port Numbers & Cơ chế Multiplexing / Demultiplexing
- **Port** là số nguyên **16-bit** ($0 \dots 65{,}535$); các *well-known ports* nằm trong khoảng $0 \dots 1023$ (HTTP = 80, FTP = 21, SMTP = 25, DNS = 53, POP3 = 110, HTTPS = 443).
- **Multiplexing (Sender):** Gom dữ liệu từ nhiều socket, gắn transport header (chứa `Src Port`, `Dst Port`), đẩy xuống IP.
- **Demultiplexing (Receiver):** Đọc header để giao đúng segment vào đúng socket.

| Tiêu chí | UDP (Không kết nối) | TCP (Hướng kết nối) |
| :--- | :--- | :--- |
| **Bộ định danh Socket** | **2-tuple:** `(Dst IP, Dst Port)` | **4-tuple:** `(Src IP, Src Port, Dst IP, Dst Port)` |
| **Hệ quả thực tế** | Mọi gói tin từ các nguồn khác nhau nhưng gửi đến cùng `(Dst IP, Dst Port)` đều đổ vào **1 UDP Socket duy nhất** | Hai client khác `(Src IP, Src Port)` cùng gửi tới `(Web Server IP, 80)` được tách vào **2 TCP Connection Sockets riêng biệt** |

## 2. Giao thức UDP (*User Datagram Protocol*)

### 2.1. Triết lý tối giản & Lý do tồn tại
- **No-frills / Best-effort:** Không kết nối (*connectionless*), không bắt tay (*no handshake*), không đảm bảo tin cậy hay thứ tự, không kiểm soát luồng hay tắc nghẽn.
- **4 lý do chọn UDP:**
  1. Không tốn độ trễ RTT bắt tay ban đầu (cực tốt cho DNS).
  2. Header siêu nhẹ: chỉ **8 bytes** (so với tối thiểu **20 bytes** của TCP → dữ liệu trong UDP nhiều hơn TCP ít nhất **12 bytes** nếu cùng kích thước segment!).
  3. Không lưu trạng thái kết nối (*stateless*) → chịu tải nhiều client hơn.
  4. Không bị kiểm soát tắc nghẽn bóp băng thông (ứng dụng thời gian thực: VoIP, họp trực tuyến, game).
- *Lưu ý:* Nếu muốn truyền tin cậy qua UDP (như **HTTP/3 / QUIC**), phải tự cài đặt ở tầng Ứng dụng.

### 2.2. Cấu trúc UDP Segment (Header cố định 8 bytes)
4 trường, mỗi trường **16 bits (2 bytes)**:
1. `Source Port #` (16 bits)
2. `Destination Port #` (16 bits)
3. `Length` (16 bits): Tổng chiều dài UDP segment (Header 8 bytes + Data), tính bằng bytes. *(Giới hạn lý thuyết tối đa $2^{16}-1 = 65{,}535$ bytes; trên IPv4 thực tế `UDP length = IP total length - IP header length`).*
4. `Checksum` (16 bits): Phát hiện lỗi bit (KHÔNG sửa lỗi).

> **Ví dụ đọc UDP Header hệ Hex (đề thi BK hay ra!):**
> Cho UDP header dạng Hex: `CB84 000D 001C 001C`
> - `Source Port` = `0xCB84` = $12\times 16^3 + 11\times 16^2 + 8\times 16 + 4 = \mathbf{52{,}100}$.
> - `Dest Port` = `0x000D` = $\mathbf{13}$.
> - `Length` = `0x001C` = $1\times 16 + 12 = \mathbf{28\text{ bytes}}$ (gồm 8 bytes header + 20 bytes data).
> - `Checksum` = `0x001C`.

### 2.3. Thuật toán tính UDP Checksum (Có nhớ vòng — *Wraparound*)
- **Tại Sender:** Chia dữ liệu thành các từ 16-bit → cộng tất cả lại → nếu có bit nhớ tràn ở bit thứ 17 thì **cộng vòng (*wraparound*)** bit `1` đó vào bit thấp nhất (LSB) → lấy **phần bù 1** (đảo `0 ↔ 1`).
- **Tại Receiver:** Cộng toàn bộ các từ 16-bit cùng trường `Checksum`. Nếu kết quả là toàn bit `1` (`FFFF`) → hợp lệ; có bất kỳ bit `0` nào → phát hiện lỗi.

## 3. Nguyên lý Truyền dữ liệu Tin cậy (RDT 1.0 → 3.0, GBN & SR)

### 3.1. Tiến hóa các giao thức RDT
- **`rdt 2.0`:** Checksum + **ACK / NAK** (lỗi nếu chính ACK/NAK bị hỏng bit).
- **`rdt 2.1`:** Thêm **Sequence Number (`0` / `1`)** để khử gói trùng lặp khi truyền lại.
- **`rdt 2.2` (*NAK-free*):** Bỏ NAK, chỉ dùng **ACK kèm Seq#** của gói đúng gần nhất → sinh khái niệm **Duplicate ACK**.
- **`rdt 3.0` (*Alternating-Bit / Stop-and-Wait*):** Thêm **Timer** để phát hiện **mất gói** và tự động truyền lại khi *Timeout*.

### 3.2. Hiệu suất Stop-and-Wait vs. Pipelining
Với Stop-and-Wait (`rdt 3.0`), bên gửi chỉ được gửi 1 gói rồi chờ trọn 1 RTT:
$$U_{\text{sender}} = \frac{L / R}{\text{RTT} + L / R}$$
*(Ví dụ: $R = 1\text{ Gbps}$, $L = 8000\text{ bits}$ → $L/R = 0.008\text{ ms}$; với $\text{RTT} = 30\text{ ms}$ → $U_{\text{sender}} \approx 0.027\%$ — cực kỳ lãng phí!)*
**Pipelining** cho phép gửi $N$ gói liên tiếp chưa cần chờ ACK, tăng hiệu suất xấp xỉ $N$ lần.

### 3.3. So sánh Go-Back-N (GBN) vs. Selective Repeat (SR)

| Tiêu chí | Go-Back-N (GBN) | Selective Repeat (SR) |
| :--- | :--- | :--- |
| **Loại ACK** | **Cumulative ACK** (ACK lũy kế đến gói $n$) | **Individual ACK** (riêng từng gói) |
| **Receiver Buffer** | **Cửa sổ nhận = 1** (vứt bỏ mọi gói sai thứ tự) | **Cửa sổ nhận $> 1$** (đệm tạm gói sai thứ tự để ghép) |
| **Timer tại Sender** | **1 Timer duy nhất** (cho gói cũ nhất chưa ACK) | **1 Timer riêng cho mỗi gói** chưa ACK |
| **Khi Timeout / Mất gói** | Truyền lại gói mất **VÀ tất cả gói sau nó** trong cửa sổ | **Chỉ truyền lại duy nhất** gói bị mất/lỗi |
| **Khi dùng trên vệ tinh (RTT lớn, có lỗi)** | Rất lãng phí băng thông | **Tối ưu nhất** |

## 4. Giao thức TCP: Cấu trúc Segment, Bắt tay 3 bước & Đóng kết nối

### 4.1. Đặc tính & Cấu trúc TCP Segment (Header chuẩn tối thiểu 20 bytes)
TCP là giao thức: **Point-to-point**, **Reliable in-order byte stream**, **Pipelined**, **Full-duplex**, **Connection-oriented**, **Flow controlled**.

Các trường chính trong 20-byte header:
- `Source Port` (16 bit) & `Destination Port` (16 bit)
- `Sequence Number` (32 bit): **Đếm theo BYTE** trong luồng byte (giá trị tối đa $2^{32}-1$).
- `Acknowledgement Number` (32 bit): Số thứ tự **byte tiếp theo đang chờ nhận** (*Cumulative ACK*).
- `Header Length` (4 bit) + các cờ: **`CWR`, `ECE`** (báo nghẽn), **`URG`, `ACK`, `PSH`, `RST`, `SYN`, `FIN`**.
- `Receive Window (rwnd)` (16 bit): Dùng cho **Flow Control**.
- `Checksum` (16 bit) & `Urgent Data Pointer` (16 bit).

> **Lưu ý Giảng viên BK — Quy tắc Byte-stream & Cumulative ACK:**
> - Nếu segment 1 có `SEQ = 120` và segment 2 có `SEQ = 140` → segment 1 mang đúng $140 - 120 = \mathbf{20\text{ bytes}}$ dữ liệu!
> - Nếu máy A gửi 8 bytes với `SEQ = 92` (các byte `92..99`) → máy B trả **`ACK = 100`** (byte kế tiếp chờ nhận).
> - Nếu segment 1 (`SEQ = 190`, 20B) **bị mất**, còn segment 2 (`SEQ = 210`) **đến nơi** → máy B vẫn giữ nguyên **`ACK = 190`** (Cumulative ACK)!
> - **Mẹo đọc Wireshark:** Nếu thấy `Ack: 644` thì byte cuối cùng bên đó *đã nhận được* là **`644 - 1 = 643`**!

### 4.2. Thiết lập kết nối (3-Way Handshake) & Đóng kết nối (4-Way Teardown)
- **Bắt tay 3 bước:**
  1. Client → Server: `SYN=1, ACK=0, seq=x`.
  2. Server → Client: `SYN=1, ACK=1, seq=y, ack=x+1` *(cấp phát bộ đệm tại bước này — lỗ hổng tấn công **SYN Flood**, phòng thủ bằng **SYN Cookies**)*.
  3. Client → Server: `ACK=1, ack=y+1` *(đã có thể gửi kèm dữ liệu từ gói thứ 3 — tức sau ít nhất **2 gói trao đổi** đầu tiên!)*.
- **Đóng kết nối 4 bước:**
  1. Client gửi `FIN=1` → 2. Server trả `ACK` → 3. Server gửi `FIN=1` → 4. Client trả `ACK` cuối và giữ trạng thái **`TIME_WAIT`** (tổng cộng **2 ACK** được gửi trong quá trình đóng kết nối).
  - **Tại sao cần `TIME_WAIT`?** Đảm bảo `ACK` cuối tới được Server (nếu mất, Server gửi lại `FIN`) và dọn sạch các gói trễ còn lang thang trên mạng.

### 4.3. Ước lượng RTT & Timeout trong TCP
$$\text{EstimatedRTT} = (1 - \alpha)\cdot \text{EstimatedRTT} + \alpha \cdot \text{SampleRTT} \quad (\alpha = 0.125)$$
$$\text{DevRTT} = (1 - \beta)\cdot \text{DevRTT} + \beta \cdot \left|\text{SampleRTT} - \text{EstimatedRTT}\right| \quad (\beta = 0.25)$$
$$\text{TimeoutInterval} = \text{EstimatedRTT} + 4 \cdot \text{DevRTT}$$

> **Ví dụ tính toán từng bước (đề thi HK2 18-19):**
> Cho $\text{EstimatedRTT}_{\text{cũ}} = 100\text{ ms}$, $\text{DevRTT}_{\text{cũ}} = 5\text{ ms}$, $\alpha = 0.125$, $\beta = 0.25$, các mẫu $\text{SampleRTT}$ lần lượt: $106, 120, 140\text{ ms}$.
> - **Bước 1 (`SampleRTT = 106`):**
>   - `EstimatedRTT` = $0.875 \times 100 + 0.125 \times 106 = 87.5 + 13.25 = \mathbf{100.75\text{ ms}}$.
>   - `DevRTT` = $0.75 \times 5 + 0.25 \times |106 - 100.75| = 3.75 + 1.3125 = \mathbf{5.0625\text{ ms}}$.
> - **Bước 2 (`SampleRTT = 120`):**
>   - `EstimatedRTT` = $0.875 \times 100.75 + 0.125 \times 120 = 88.15625 + 15 = \mathbf{103.16\text{ ms}}$.
>   - `DevRTT` = $0.75 \times 5.0625 + 0.25 \times |120 - 103.15625| \approx 3.797 + 4.211 = \mathbf{8.01\text{ ms}} \approx 8\text{ ms}$!
> - **Bước 3 (`SampleRTT = 140`):**
>   - `EstimatedRTT` = $0.875 \times 103.15625 + 0.125 \times 140 \approx 90.262 + 17.5 = \mathbf{107.76\text{ ms}}$ *(hoặc `107.67` tùy làm tròn bước trước)*.

### 4.4. Fast Retransmit
- Khi Sender nhận được **3 Duplicate ACKs liên tiếp** (tức tổng cộng **4 ACK** cùng giá trị: 1 ACK đầu + 3 ACK lặp), TCP **lập tức truyền lại** segment bị mất mà không cần chờ *Timeout*.

## 5. Điều khiển Dòng (*Flow Control*) & Điều khiển Tắc nghẽn (*Congestion Control*)

### 5.1. So sánh Flow Control vs. Congestion Control

| Tiêu chí | Flow Control (Điều khiển dòng) | Congestion Control (Điều khiển tắc nghẽn) |
| :--- | :--- | :--- |
| **Mục tiêu bảo vệ** | Bảo vệ bộ đệm **Receiver** khỏi tràn | Bảo vệ **Mạng lõi / Routers** khỏi sụp đổ |
| **Biến điều tiết** | **`rwnd`** (Receive Window trong TCP header) | **`cwnd`** (Congestion Window do Sender tự giữ) |
| **Công thức** | $\text{rwnd} = \text{RcvBuffer} - (\text{LastByteRcvd} - \text{LastByteRead})$ | $\text{Rate} \approx \dfrac{\text{cwnd}}{\text{RTT}}$ |

- **Ràng buộc kép tại Sender:** $\text{Unacked Data} \le \min(\text{cwnd}, \text{rwnd})$.
- **Chống Deadlock khi `rwnd = 0`:** Sender định kỳ gửi **gói thăm dò 1 byte (*1-byte Probe Segment*)** để ép Receiver phản hồi lại `rwnd` mới nhất khi buffer đã trống.

### 5.2. Ba pha của TCP Congestion Control (AIMD, Slow Start, Tahoe vs. Reno)
1. **Slow Start (Khởi động chậm):** Khởi đầu $\text{cwnd} = 1\text{ MSS}$. Mỗi khi nhận 1 ACK tăng `cwnd` thêm `1 MSS` → **tăng theo HÀM MŨ ($\times 2$ sau mỗi RTT)** cho đến khi chạm ngưỡng `ssthresh`!
2. **Congestion Avoidance (Tránh tắc nghẽn — *Additive Increase*):** Khi $\text{cwnd} \ge \text{ssthresh}$, tăng **tuyến tính** (`+1 MSS` sau mỗi RTT).
3. **Phản ứng khi mất gói (*Multiplicative Decrease*):**

| Sự kiện mất gói | **TCP Tahoe** | **TCP Reno** |
| :--- | :--- | :--- |
| **Hết giờ (*Timeout*)** | `ssthresh = cwnd / 2`; **`cwnd = 1 MSS`** → quay lại *Slow Start* | `ssthresh = cwnd / 2`; **`cwnd = 1 MSS`** → quay lại *Slow Start* |
| **3 Duplicate ACKs** | `ssthresh = cwnd / 2`; **`cwnd = 1 MSS`** → quay lại *Slow Start* | `ssthresh = cwnd / 2`; **`cwnd = ssthresh`** (*Fast Recovery*) → chuyển sang *Congestion Avoidance* (tăng tuyến tính) |

- **Tính công bằng (*TCP Fairness*):** AIMD giúp $K$ luồng TCP có cùng RTT chia đều liên kết cổ chai tốc độ $R$ (mỗi luồng $R/K$). Ngược lại, **UDP không có kiểm soát tắc nghẽn** nên sẽ chèn ép TCP khi dùng chung đường truyền nghẽn.
- **Đường truyền tốc độ rất cao (Gigabit/BDP lớn):** Dùng **TCP CUBIC** (hàm bậc ba) để khôi phục nhanh hơn mức `+1 MSS/RTT` truyền thống.

## 6. Mẹo thi & Các bẫy thường gặp ở Chương 3

- **Số byte gửi thực tế qua TCP (bài toán overhead):** File $L = 2^{16} = 65{,}536\text{ bytes}$, $\text{MSS} = 512\text{ bytes}$ → số segment = $65536 / 512 = 128$ segments. Nếu mỗi segment gắn `56 bytes` header → tổng bytes truyền = $128 \times (512 + 56) = \mathbf{72{,}704\text{ bytes}}$!
- **Hiệu suất dữ liệu thật (payload efficiency):** Thông điệp 60 bytes + TCP header (20B) + IP header (20B) = 100 bytes → hiệu suất = $60 / 100 = \mathbf{60\%}$.
- **Bẫy `Slow Start`:** Tên là "chậm" nhưng tăng **gấp đôi mỗi RTT (hàm mũ)**!
- **Bẫy `TCP Reno` khi 3 Dup ACKs:** `cwnd` giảm một nửa và chuyển sang tăng **tuyến tính** (chú ý: tài liệu PDF ôn tập cũ trên mạng đôi khi highlight nhầm "hàm mũ" — **đừng bị lừa**!).
- **Bẫy `TCP Tahoe`:** Mọi bất thường (cả Timeout lẫn 3 Dup ACKs) đều đặt **`cwnd = 1 MSS`**.

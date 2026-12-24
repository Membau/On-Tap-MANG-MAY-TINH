# Chương 7: An ninh Mạng Máy tính (*Network Security*)

> Giáo trình ôn tập chi tiết theo toàn bộ 44 slide `ChuongVII.pdf` học phần **CO3093 - Mạng máy tính** (ĐH Bách Khoa — ĐHQG-HCM).

## 1. Nền tảng An ninh Mạng & Các kiểu tấn công

### 1.1. Bốn yêu cầu bảo mật cốt lõi
1. **Bí mật (*Confidentiality*):** Chỉ người gửi và người nhận hợp lệ hiểu nội dung thông điệp.
2. **Xác thực (*Authentication*):** Xác minh đúng danh tính bên giao tiếp.
3. **Toàn vẹn thông điệp (*Integrity*):** Đảm bảo dữ liệu không bị sửa đổi trên đường truyền.
4. **Tính sẵn sàng (*Availability*):** Dịch vụ hoạt động ổn định, chống tấn công từ chối dịch vụ (DoS/DDoS).

### 1.2. Năm hành vi của kẻ tấn công (*Trudy*) & Các loại mã độc
- **5 hành vi:** Nghe lén (*Eavesdrop*), Chèn dữ liệu (*Insert*), Mạo danh (*Impersonation*), Chiếm phiên (*Hijacking*), Từ chối dịch vụ (*DoS*).
- **Trojan Horse:** Phần mềm độc hại **ẩn bên trong một phần mềm hữu ích** khi người dùng chủ động cài đặt (khác với *Virus* lây vào file/cần người kích hoạt và *Worm* tự lan truyền qua mạng không cần tương tác).

## 2. Mật mã học: Đối xứng, Bất đối xứng (RSA) & Thỏa thuận khóa (Diffie-Hellman)

### 2.1. So sánh Mã hóa Khóa đối xứng vs. Khóa công khai (Bất đối xứng)

| Tiêu chí | Đối xứng (*Symmetric Key*) | Bất đối xứng (*Public Key*) |
| :--- | :--- | :--- |
| **Số lượng khóa** | **1 khóa chung** $K_S$ (DES 56-bit, **AES** 128/192/256-bit) | **2 khóa:** Public ($K^+$ công khai) & Private ($K^-$ giữ bí mật) |
| **Số khóa cho nhóm $N$ người** | $\dfrac{N(N-1)}{2}$ khóa (mỗi cặp 1 khóa riêng) | **$2N$** khóa (mỗi người 1 cặp khóa) |
| **Tốc độ xử lý** | **Cực nhanh** | Rất chậm (tính toán số mũ lớn) |
| **Phân phối khóa** | Khó (bài toán *con gà — quả trứng*) | Dễ dàng (công bố $K^+$ rộng rãi) |
| **Ứng dụng chính** | Mã hóa dữ liệu lớn | Trao đổi khóa phiên, **chữ ký số** |

> **Lưu ý Giảng viên BK — Quy tắc sử dụng khóa BẤT DI BẤT DỊCH:**
> - **Gửi thông điệp bí mật cho Alice:** Bob mã hóa bằng **Public key của Alice ($K_A^+$)** → chỉ Alice giải mã được bằng **Private key của Alice ($K_A^-$)**.
> - **Tạo Chữ ký số của Alice:** Alice ký (mã hóa bản băm) bằng **Private key của Alice ($K_A^-$)** → ai cũng xác minh được bằng **Public key của Alice ($K_A^+$)**.

### 2.2. Thuật toán RSA & Trao đổi khóa Diffie-Hellman
- **RSA:** Với bản rõ $m$, bản mã $c$, khóa công khai $(n, e)$, khóa bí mật $(n, d)$:
  $$c = m^e \bmod n \qquad \text{và} \qquad m = c^d \bmod n$$
  *(An toàn dựa trên độ khó phân tích số nguyên lớn $n$ ra thừa số nguyên tố.)*
- **Diffie-Hellman (thỏa thuận khóa chung qua kênh mở):**
  - Công khai $g, p$; Alice chọn bí mật $a$, Bob chọn bí mật $b$.
  - Alice gửi $T_A = g^a \bmod p$; Bob gửi $T_B = g^b \bmod p$.
  - Khóa chung: $K_S = (T_B)^a \bmod p = (T_A)^b \bmod p = g^{ab} \bmod p$.

## 3. Hàm Băm (*Hash*), MAC & Chữ ký số (*Digital Signature*)

### 3.1. Hàm băm mật mã $h = H(x)$
Có **3 tính chất bắt buộc**:
1. **Độ dài đầu ra cố định** (ví dụ MD5: 128 bit, SHA-256: 256 bit) bất kể $x$ dài hay ngắn.
2. **Tính một chiều (*Pre-image resistance*):** Từ $h$ không thể dịch ngược ra $x$.
3. **Chống đụng độ (*Collision resistance*):** Rất khó tìm $x \neq y$ sao cho $H(x) = H(y)$.
→ Dùng để kiểm chứng **tính toàn vẹn** thông điệp.

### 3.2. Mã xác thực thông điệp (MAC) vs. Chữ ký số (*Digital Signature*)
- **MAC:** Hai bên dùng chung khóa bí mật $s$, tính $\text{MAC} = H(m + s)$ rồi gửi kèm $[m + \text{MAC}]$.
  - **Nhược điểm:** **Không chống chối bỏ (*Non-repudiation*)** vì cả Alice lẫn Bob đều biết $s$ nên tòa án không thể chứng minh ai là người tạo ra MAC!
- **Chữ ký số:** Alice băm $m \to H(m)$ rồi mã hóa bằng **Private key của mình ($K_A^-$)** tạo $K_A^-(H(m))$. Bob giải mã bằng $K_A^+$ và so với $H(m)$ tự tính.
  - **Ưu điểm:** Vừa xác thực, vừa toàn vẹn, vừa **chống chối bỏ** vì chỉ duy nhất Alice giữ $K_A^-$.
- **Xác thực khóa công khai:** Dùng **Chứng chỉ số (*Digital Certificate*)** do **CA (*Certificate Authority*)** ký trong hạ tầng **PKI** để tránh kẻ tấn công mạo danh khóa công khai.

## 4. Bảo mật phân tầng: PGP (Ứng dụng), TLS (Giao vận), IPsec (Mạng)

### 4.1. PGP (Email) — Mã hóa lai (*Hybrid Encryption*)
Kết hợp tốc độ của khóa đối xứng và tiện lợi của khóa công khai:
$$\text{Gói PGP} = \Big[\, K_B^+(K_S) \,\Big] + \Big[\, K_S\big(m + K_A^-(H(m))\big) \,\Big]$$
*(Tạo khóa phiên $K_S$ mã hóa dữ liệu + chữ ký số; mã hóa $K_S$ bằng Public key của Bob).*

### 4.2. TLS / SSL (Bảo mật TCP — HTTPS cổng 443)
- Nằm giữa tầng Ứng dụng và TCP; **sử dụng CẢ HAI loại mã hóa**: *Public-key* (trong bước bắt tay trao đổi khóa) và *Symmetric-key* (mã hóa dữ liệu truyền tốc độ cao).
- **4 bước TLS Handshake:**
  1. `Client Hello` (danh sách thuật toán + *Client Nonce*).
  2. `Server Hello & Certificate` (chứng chỉ chứa Public key $K_B^+$ + *Server Nonce*).
  3. `Key Exchange`: Client gửi $K_B^+(\text{Pre-Master Secret})$.
  4. `MAC Verification`: Xác thực toàn bộ bản tin bắt tay.
- **Dẫn xuất 4 khóa phiên (KDF):** $E_c, M_c$ (Client→Server) và $E_s, M_s$ (Server→Client).
- **Chống tấn công trong TLS:**
  - *Tráo thứ tự / phát lại gói tin:* Đưa **Sequence Number** vào phép tính MAC.
  - *Phát lại kết nối cũ (Connection Replay):* Dùng **Nonces** ngẫu nhiên mỗi phiên.
  - *Cắt đứt phiên (Truncation Attack):* Xác thực trường `Type` của TLS Header bằng MAC.

### 4.3. IPsec & VPN (Tầng Mạng)
- Bảo vệ toàn diện (*Blanket coverage*) cho mọi giao thức bên trên (TCP, UDP, ICMP) qua **VPN Tunnel**.
- **So sánh AH vs. ESP:**
  - **AH (*Authentication Header*):** Toàn vẹn + Xác thực; **KHÔNG mã hóa**.
  - **ESP (*Encapsulation Security Payload*):** Toàn vẹn + Xác thực + **Có mã hóa** (phổ biến nhất).
- **Tunnel Mode (ESP):** Mã hóa cả `Original IP header + Payload + ESP trailer`, bọc ngoài bởi `New IP header`. Kẻ nghe lén trên Internet **không biết** gói tin bên trong là HTTP hay SMTP hay cổng nào!
- **SA (*Security Association*):** Kênh logic một chiều định danh bởi **SPI**; tự động thỏa thuận khóa qua **IKE (Phase 1 & Phase 2)**.

| Tiêu chí | PGP (Tầng Ứng dụng) | TLS/SSL (Tầng Giao vận) | IPsec / VPN (Tầng Mạng) |
| :--- | :--- | :--- | :--- |
| **Phạm vi bảo vệ** | 1 ứng dụng (Email) | Mọi ứng dụng chạy TCP | Toàn bộ lưu lượng IP |
| **Cơ chế khóa** | Lai (Public + Symmetric) | Lai (Public + Symmetric) | IKE + Symmetric (ESP/AH) |
| **Độ trong suốt** | Thấp (người dùng thao tác) | Cao (ổ khóa HTTPS) | Tuyệt đối (chạy ngầm ở router/OS) |

## 5. Bảo mật Wi-Fi (WEP → WPA2 → WPA3)

- **WEP (1997 — đã bị bẻ gãy):** Dùng RC4 với `(Key 40-bit + IV 24-bit)`. Do **IV quá ngắn (24-bit)** nên bị lặp lại sau vài giờ → kẻ tấn công lấy 2 bản mã trùng IV tính:
  $$C_1 \oplus C_2 = P_1 \oplus P_2$$
  để triệt tiêu dòng khóa $S$ và khôi phục bản rõ!
- **WPA (2003):** Bản vá tạm thời dùng **TKIP**.
- **WPA2 (IEEE 802.11i, 2004):** Chuẩn phổ biến, dùng **AES** mạnh, gồm **4 pha**: (1) Khám phá, (2) Xác thực EAP/RADIUS, (3) **4-Way Handshake** sinh *Session Key* riêng cho từng máy dựa trên *Nonce* (**nên ở quán cafe dùng chung mật khẩu Wi-Fi, người khác vẫn không giải mã được gói của bạn!**), (4) Truyền dữ liệu mã hóa AES.
- **WPA3 (2018):** Chống dò mật khẩu từ điển (*brute-force*) và tăng cường bảo mật cho thiết bị IoT.

## 6. Tường lửa (*Firewalls*) & Hệ thống Phát hiện/Ngăn chặn Xâm nhập (*IDS/IPS*)

### 6.1. Ba thế hệ Tường lửa (Firewall)

| Thế hệ | Cách hoạt động | Ưu điểm | Nhược điểm |
| :--- | :--- | :--- | :--- |
| **Stateless Packet Filter** | Lọc độc lập từng gói theo IP, Port, cờ TCP | Siêu nhanh, ít tốn tài nguyên | Không nhớ ngữ cảnh kết nối |
| **Stateful Packet Filter** | Giữ bảng trạng thái các kết nối TCP đang mở | Chặn gói lạ không thuộc phiên | Tốn CPU/RAM lưu trạng thái |
| **Application Gateway (Proxy)** | Kiểm tra sâu dữ liệu tầng Ứng dụng (HTTP, SMTP) | Xác thực người dùng & lọc nội dung tốt | Độ trễ cao nhất, cấu hình riêng từng ứng dụng |

### 6.2. IDS / IPS & Phòng thủ chiều sâu (*Defense in Depth*)
- **Tại sao cần IDS/IPS?** Firewall truyền thống thường chỉ nhìn Header (IP/Port) nên **bó tay** nếu mã độc giấu trong file PDF gửi qua cổng hợp lệ 80/443.
- **IDS/IPS** thực hiện **Kiểm tra sâu gói tin (*Deep Packet Inspection — DPI*)** trên cả Payload:
  - *Signature-based:* Đối chiếu chữ ký mã độc đã biết.
  - *Anomaly-based:* Phát hiện hành vi bất thường (có thể phát hiện **Zero-day**).
  - **IDS** chỉ *cảnh báo* (đặt nghe lén song song); **IPS** đặt *in-line* để *tự động chặn đứng*.
- **4 lớp Phòng thủ chiều sâu:** `Router biên (Stateless)` → `Firewall chính (Stateful)` → `IDS/IPS (DPI)` → `Thiết bị đầu cuối (Antivirus / Firewall cá nhân)`.

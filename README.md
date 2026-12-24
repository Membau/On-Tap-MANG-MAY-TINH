# Ôn thi Cuối kỳ Mạng Máy Tính (CO3093 - ĐH Bách Khoa TPHCM)

Ứng dụng **Streamlit** tổng hợp toàn bộ:
- **Tài liệu ôn tập chi tiết Chương 1 → Chương 7** (biên soạn từ 12 bộ slide CO3093 theo phong cách giáo trình thu gọn của Giảng viên BK).
- **Ngân hàng Quiz tổng hợp** từ `Test For Revision`, `With Keys`, `ÔN THI MMT` và 24 ảnh đề thi `DE/`, đã dịch sang Tiếng Việt, lọc trùng lặp, chấm & giải thích chi tiết từng phương án ngay khi chọn.
- **Tối ưu cho cả Laptop & iPhone 15** (chế độ Focus 1 câu/lần, `@st.fragment` chống giật/nhảy đầu trang, CSS `overscroll-behavior-y: none` hạn chế load lại trang khi cuộn trên Safari).
- **Đồng bộ tiến độ qua GitHub Secret Gist** (bảo vệ bằng Tên + Mã PIN, không commit vào nhánh code nên không làm reboot Streamlit Cloud).

---

## 1. Chạy thử trên máy tính (Local)

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Nếu chưa cấu hình GitHub Gist, app vẫn chạy bình thường ở **Local Mode** (có hỗ trợ xuất/nhập JSON thủ công ở mục **Đồng bộ & Cài đặt**).

---

## 2. Tạo GitHub Secret Gist để đồng bộ Laptop ↔ iPhone 15

### Bước A: Tạo Secret Gist
1. Truy cập https://gist.github.com (đăng nhập bằng tài khoản GitHub của bạn).
2. Đặt tên file: **`mmt_progress.json`**
3. Nội dung ban đầu:
   ```json
   {"users": {}}
   ```
4. Bấm **Create secret gist**.
5. Copy chuỗi **GIST_ID** ở cuối URL (ví dụ `https://gist.github.com/tenban/abc123def456...` → `GIST_ID = "abc123def456..."`).

### Bước B: Tạo Personal Access Token (quyền `gist`)
1. Vào GitHub → **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)**.
2. Bấm **Generate new token (classic)**.
3. Chọn **chỉ 1 quyền duy nhất**: tích ô **`gist`**.
4. Đặt thời hạn tùy chọn rồi bấm **Generate token** và copy chuỗi `ghp_...`.

### Bước C: Khai báo Secrets khi chạy Local (tùy chọn)
Sao chép `.streamlit/secrets.toml.example` thành `.streamlit/secrets.toml` và điền:
```toml
GITHUB_TOKEN = "ghp_..."
GIST_ID = "abc123def456..."
```
*(File `.streamlit/secrets.toml` đã được `.gitignore` chặn sẵn — không bao giờ bị push lên GitHub!)*

---

## 3. Deploy lên Streamlit Community Cloud (`streamlit.app`)

1. Tạo một repository mới trên GitHub (ví dụ `mmt-ck-bktphcm`).
2. Push thư mục dự án lên repo đó (`.gitignore` đã tự loại bỏ các thư mục PDF/DOCX/JPG gốc ~80MB):
   ```bash
   git remote add origin https://github.com/<tai-khoan>/<ten-repo>.git
   git branch -M main
   git push -u origin main
   ```
3. Truy cập https://share.streamlit.io → **Create app** → chọn repo, nhánh `main`, file chính `streamlit_app.py`.
4. Trước hoặc sau khi deploy, mở **Settings → Secrets** và dán:
   ```toml
   GITHUB_TOKEN = "ghp_..."
   GIST_ID = "abc123def456..."
   ```
5. Bấm **Save** — mở link app trên cả Laptop và iPhone 15, đăng nhập cùng **Tên + Mã PIN** là tiến độ tự đồng bộ tức thì!

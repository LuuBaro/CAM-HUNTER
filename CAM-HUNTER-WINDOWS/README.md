<p align="center">
  <img src="https://i.postimg.cc/bYgSwgNK/Lucid-Realism-Create-a-highresolution-dark-hackerthemed-banner-0.jpg" alt="Cam Hack Banner" width="700">
</p>

🛡️ CAM-HUNTER WINDOWS v1.2.6
**Cam-Hunter** là một công cụ mạnh mẽ được thiết kế để quét và tìm kiếm các IP Camera công khai trên toàn thế giới thông qua các bộ lọc thông minh và Google Dorking nâng cao. Bản port Windows này hỗ trợ giao diện màu sắc, tính năng Deep Search và bộ kiểm tra bảo mật (Security Checker).

---

## 📸 Giao diện ứng dụng (Preview)
<p align="center">
  <img src="https://i.postimg.cc/mD3fGjH8/camhunter-preview.png" alt="Cam Hunter Interface Preview" width="700">
</p>

---

## 🚀 Tính năng nổi bật
-   🔍 **Quét theo Quốc gia:** Tìm kiếm camera theo mã quốc gia (VD: `VN`, `US`, `JP`).
-   🏭 **Quét theo Nhà sản xuất:** Lọc theo các hãng lớn như `Axis`, `Sony`, `Panasonic`.
-   🌍 **Quét theo Múi giờ:** Hỗ trợ quét theo thành phố (VD: `Asia/Saigon`).
-   🏷️ **Quét theo Tag:** Tìm camera trong `Restaurant`, `Office`, `Beach`, v.v.
-   🎯 **Domain Hunting (Mới):** Săn lùng camera qua các tên miền DNS động (`no-ip`, `duckdns`).
-   🛡️ **Security Checker:** Tự động kiểm tra các thông tin đăng nhập mặc định yếu.

---

## 📥 Yêu cầu cấu hình
Để chạy công cụ này, máy tính của bạn cần có:
1.  **Python 3.10+**: [Tải tại đây](https://www.python.org/downloads/) (Lưu ý tích chọn *"Add Python to PATH"* khi cài đặt).
2.  **Kết nối Internet:** Để tải thư viện và thực hiện quét.
3.  **Quyền Admin:** Đôi khi cần thiết để cài đặt thư viện hệ thống.

---

## 🛠 Hướng dẫn sử dụng chi tiết

### Bước 1: Truy cập vào thư mục
Mở thư mục dự án trên máy tính của bạn:
```bash
cd CAM-HUNTER-WINDOWS
```

### Bước 2: Khởi chạy công cụ
Cách đơn giản nhất là nháy đúp chuột vào file:
👉 **`launcher.bat`**

File này sẽ tự động:
- Kiểm tra và cài đặt Python/Pip.
- Tải các thư viện cần thiết (`requests`, `rich`, `googlesearch-python`).
- Khởi động giao diện quét chính.

### Bước 3: Thao tác trong Menu
- Chọn **1 - 5** tương ứng với mục đích tìm kiếm.
- Nhập từ khóa (Ví dụ: Mục 1 nhập `VN`, Mục 5 nhập `Vietnam`).
- **Lưu ý:** Nếu Insecam không có kết quả, chương trình sẽ tự động kích hoạt **Deep Search (Google Dorks)** để tìm thêm.

---

## 📂 Quản lý kết quả
Tất cả kết quả quét thành công sẽ được lưu tự động vào thư mục:
`CAM-HUNTER-WINDOWS/output/` dưới dạng file `.txt`.

---

## ⚖️ Miễn trừ trách nhiệm (Disclaimer)
**XIN HÃY ĐỌC KỸ:**
1.  **Mục đích giáo dục:** Công cụ này được tạo ra hoàn toàn cho mục đích giáo dục, nghiên cứu an ninh mạng và nâng cao nhận thức về bảo mật quyền riêng tư.
2.  **Trách nhiệm pháp lý:** Tác giả không chịu bất trách nhiệm nào đối với bất kỳ thiệt hại trực tiếp hoặc gián tiếp, hoặc việc sử dụng sai mục đích công cụ này dẫn đến vi phạm pháp luật. Việc truy cập trái phép vào hệ thống của người khác là hành vi vi phạm pháp luật tại nhiều quốc gia.
3.  **Quyền riêng tư:** Hãy luôn là một hacker có đạo đức (Ethical Hacker). Đừng xâm phạm đời tư của người khác.

---

## 📝 Bản quyền & Tác giả
- **Base Version:** Original Cam-Hunter
- **Windows Port Build:** Antigravity AI
- **Status:** Stable v1.2.6 Final

---
<p align="center">
  <b>HAPPY HUNTING! 📡</b>
</p>

<p align="center">
  <img src="https://i.postimg.cc/bYgSwgNK/Lucid-Realism-Create-a-highresolution-dark-hackerthemed-banner-0.jpg" alt="Cam Hack Banner" width="700">
</p>

# 📡 CAM-HUNTER (Multi-Platform Support)
**Cam-Hunter** là công cụ quét IP Camera mạnh mẽ, hỗ trợ cả hai nền tảng chính: **Windows** và **Linux/Unix**. Với bộ lọc thông minh và khả năng quét sâu (Deep Search), bạn có thể tìm kiếm hàng ngàn thiết bị camera công khai trên toàn cầu.

---

## 🛠 Lựa chọn phiên bản phù hợp

### 1. Phiên bản dành cho Windows (Recommended)
Đây là phiên bản được tối ưu hóa mới nhất, giao diện màu sắc, dễ sử dụng cho người dùng Windows.
- **Thư mục:** `CAM-HUNTER-WINDOWS/`
- **Cách chạy:** 
  1. Vào thư mục `CAM-HUNTER-WINDOWS`.
  2. Nháy đúp file **`launcher.bat`**.
  3. Mọi thư viện sẽ tự động cài đặt.

### 2. Phiên bản dành cho Linux / Unix
Phiên bản gốc dành cho các hệ điều hành dựa trên Linux (Ubuntu, Kali Linux, Parrot, v.v.)
- **Thư mục:** Gốc (`/`)
- **Cách chạy:**
  1. Cài đặt Python 3.
  2. Cài đặt thư viện: `pip install -r requirements.txt`
  3. Chạy lệnh: `python3 cam-hunter.py`

---

## 🚀 Tính năng chính
-   🔍 **Advanced Filtering:** Quét theo Quốc gia, Nhà sản xuất, Múi giờ và Tag.
-   🎯 **Deep Search:** Tự động sử dụng Google Dorks nếu dữ liệu trực tiếp từ Insecam bị thiếu.
-   🛡️ **Security Check:** Kiểm tra mật khẩu mặc định (Admin/Admin, Admin/12345).
-   💾 **Auto-Save:** Lưu kết quả tự động vào thư mục `output/`.

---

## 📂 Cấu trúc dự án (Project Structure)
Dành cho các nhà phát triển muốn đóng góp hoặc mở rộng tính năng:
-   `CAM-HUNTER-WINDOWS/main.py`: Chứa logic giao diện (CLI), điều hướng menu và xử lý hiển thị kết quả.
-   `CAM-HUNTER-WINDOWS/core/scanner.py`: **Trái tim của ứng dụng**. Chứa class `CamScanner` xử lý:
    -   `get_cam_links()`: Logic cào (scraping) nội dung web và lọc IP rác.
    -   `scan_google()`: Logic xử lý Google Dorking.
    -   `check_security()`: Logic kiểm tra mật khẩu yếu (Brute-force nhẹ).
-   `output/`: Thư mục lưu trữ kết quả đầu ra.

---

## 🗺️ Lộ trình phát triển (Developer Roadmap)
Nếu bạn muốn mở rộng công cụ này, đây là những hướng đi gợi ý:

### 1. Mở rộng nguồn dữ liệu (Data Sources)
Hiện tại công cụ chủ yếu lấy từ Insecam. Bạn có thể mở rộng thêm bằng cách viết thêm các phương thức cào dữ liệu từ:
-   **Shodan API / Censys API:** Lấy dữ liệu trực tiếp từ các bộ máy tìm kiếm thiết bị IoT.
-   **Zoomeye:** Một nguồn dữ liệu camera cực lớn khác.

### 2. Nâng cấp bộ lọc (Filtering AI)
-   Phát triển thêm logic nhận diện hãng camera dựa trên tiêu đề trang hoặc cấu trúc HTML đặc thù (Banner Grabbing).
-   Thêm tính năng chụp ảnh màn hình tự động (Screenshot) bằng thư viện `OpenCV` hoặc `Playwright`.

### 3. Tăng cường Bảo mật & Quét
-   Thêm nhiều bộ mẫu mật khẩu (Credentials) cho các hãng đặc thù như Hikvision, Dahua.
-   Viết thêm module kiểm tra lỗi CVE phổ biến của camera.

---

## ⚖️ Miễn trừ trách nhiệm (Legal Disclaimer)
**CAM-HUNTER** được cung cấp cho mục đích nghiên cứu và giáo dục về an ninh mạng. 
- Chúng tôi **không khuyến khích** và **không chịu trách nhiệm** cho bất kỳ hành động truy cập trái phép hoặc vi phạm quyền riêng tư của người khác. 
- Việc sử dụng công cụ này vào mục đích bất hợp pháp có thể dẫn đến hậu quả nghiêm trọng về pháp luật tại quốc gia của bạn.
- **Hãy luôn tuân thủ đạo đức nghề nghiệp của một Hacker.**

---

## 📂 Chi tiết từng phiên bản
| Hệ điều hành | Folder | Entry Point | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Windows** | `/CAM-HUNTER-WINDOWS` | `launcher.bat` | Có bộ lọc rác (Anti-Junk) nâng cao |
| **Linux** | `/` | `cam-hunter.py` | Hỗ trợ tốt trên Kali Linux |

---
<p align="center">
  <b>Happy & Ethical Hunting! 📡</b>
</p>
"# CAM-HUNTER" 

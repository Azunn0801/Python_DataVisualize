# Project 2: Data Visualization (Trực quan hóa Dữ liệu)

**Sinh viên thực hiện:** Nguyễn Anh Dũng, Phạm Thanh Phong, Nguyễn Minh Khôi
**Mã sinh viên:** N24DTCN107, N24DTCN, N24DTCN
**Môn học:** Lập trình Python

## 1. Giới thiệu dự án
Dự án này tập trung vào việc tạo ra các biểu đồ trực quan hóa dữ liệu từ đơn giản đến phức tạp, sử dụng ngôn ngữ Python và các thư viện mạnh mẽ như Matplotlib và Plotly. Dự án bao gồm việc tự sinh dữ liệu, xử lý dữ liệu tải về (CSV, JSON) và làm việc với API thực tế.

Cấu trúc dự án dựa trên cuốn sách *Python Crash Course, 2nd Edition* (Chương 15, 16, 17).

## 2. Cấu trúc thư mục
Dự án được chia thành 5 module chính:

* **01_random_walk/**: Mô phỏng chuyển động ngẫu nhiên (Random Walk).
* **02_rolling_dice/**: Mô phỏng xác suất thống kê khi tung xúc xắc.
* **03_weather_data/**: Phân tích và so sánh nhiệt độ thời tiết từ dữ liệu CSV.
* **04_earthquakes/**: Bản đồ trực quan hóa các trận động đất trên thế giới từ dữ liệu JSON.
* **05_github_api/**: Biểu đồ xếp hạng các dự án Python phổ biến nhất trên GitHub qua API.
* **data/**: Chứa các file dữ liệu nguồn (.csv, .json).

## 3. Cài đặt môi trường

Để chạy dự án, vui lòng cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
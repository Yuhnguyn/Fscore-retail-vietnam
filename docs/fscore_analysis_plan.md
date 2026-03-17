# Kế hoạch phân tích Dữ liệu F-Score (2022 - 2025)

## 1. Loại bỏ dữ liệu nhiễu/thiếu
- Đọc dữ liệu từ file `Consumergoods_FS(Update).csv`.
- Đã phát hiện và loại bỏ **100** mã cổ phiếu không có dữ liệu CFA18 năm 2025.
- Số lượng mã cổ phiếu hợp lệ đưa vào phân tích: **156** mã.
- Quy tắc: Nếu thiếu `BSA67_25` nhưng không thiếu `CFA18_25`, mặc định `BSA67_25 = 0` và tiếp tục giữ lại mã cổ phiếu đó.

## 2. Kế hoạch trực quan hóa dữ liệu
Chúng ta sẽ sử dụng thư viện `matplotlib` và `seaborn` để tạo các biểu đồ sau giúp minh họa chi tiết kết quả F-score.

### 2.1. Biểu đồ phân phối điểm F-score (Histogram/KDE)
- **Biểu đồ:** Histogram hoặc đường cong tỉ trọng (KDE) của điểm số F-Score từ 0 đến 9.
- **Ý nghĩa:** Cho thấy điểm số tập trung nhiều ở ngưỡng nào mỗi năm (2022-2025). So sánh tổng thể sức khỏe tài chính giữa các năm.

### 2.2. Biểu đồ Boxplot F-Score qua các năm
- **Biểu đồ:** Biểu đồ hộp (Boxplot) thể hiện F-Score của ngành hàng tiêu dùng từ năm 2022 đến 2025.
- **Ý nghĩa:** Trực quan hóa giá trị trung vị, khoảng tứ phân vị và dễ dàng phát hiện xu hướng tăng/giảm sức khỏe trung bình chung của ngành, cùng với các doanh nghiệp ngoại lai (Outliers).

### 2.3. Biểu đồ cột phân chia nhóm rủi ro (Bar Chart)
- **Biểu đồ:** Bar Chart xếp chồng (Stacked Bar) hoặc cụm (Grouped Bar) theo 3 phân lớp Piotroski:
  - Nhóm Tốt (Điểm 7-9): Tình hình tài chính khỏe mạnh.
  - Nhóm Trung bình (Điểm 4-6): Tình hình tài chính bình thường.
  - Nhóm rủi ro/Yếu (Điểm 0-3): Tình hình tài chính yếu kém.
- **Ý nghĩa:** Nắm bắt tỉ trọng các công ty đang ở trạng thái an toàn hay nguy hiểm thay đổi như thế nào sau 4 năm.

### 2.4. Biểu đồ xu hướng (Line Chart) top thay đổi F-score mạnh nhất
- **Biểu đồ:** Line Chart theo dõi diễn biến điểm số F-score của top các công ty nổi bật (tăng mạnh nhất và giảm mạnh nhất).
- **Ý nghĩa:** Tìm ra các công ty phục hồi ngoạn mục hoặc suy sụp bất thường từ 2022 - 2025.

### 2.5. Heatmap ma trận chuyển trạng thái
- **Biểu đồ:** Heatmap (Ma trận nhiệt).
- **Ý nghĩa:** Xem sự tương quan F-Score giữa các năm, hoặc đo lường tỉ lệ doanh nghiệp chuyển từ mức độ (ví dụ) 'Trung bình' năm 2024 sang mức 'Tốt' hoặc 'Yếu' năm 2025.

# Mô hình Chấm điểm Trạng thái Tài chính Piotroski F-Score: Ngành Bán lẻ Việt Nam (2020-2025)

## 📌 Tổng quan Dự án (Overview)
Repository này lưu trữ một mô hình tài chính định lượng chuyên sâu được xây dựng trên **Excel** và mở rộng ứng dụng **Python** để đánh giá sức khỏe tài chính, phân loại rủi ro tín dụng cho **256 doanh nghiệp ngành hàng tiêu dùng - bán lẻ** tại Việt Nam trong giai đoạn 2020 - 2025. Thông qua hệ thống chấm điểm dựa trên **Mô hình Piotroski F-Score**, dự án trực tiếp chuyển hóa các thông tin rời rạc từ Báo cáo Tài chính thành các tín hiệu định lượng tự động.

## 🎯 Bài toán Kinh doanh & Mục tiêu (Business Problem & Objective)
Tại thị trường cận biên như Việt Nam, việc đánh giá rủi ro theo các hệ số cơ bản truyền thống gặp nhiều rào cản do thiếu đồng nhất trong quy chuẩn kế toán.

**Mục tiêu dự án:**
1. Xây dựng một quy trình làm sạch (Data Wrangling) và chuẩn hóa dữ liệu tài chính lịch sử phức tạp (Bảng CĐKT, Báo cáo KQKD, Lưu chuyển Tiền tệ).
2. Tự động hóa tính toán 9 tiêu chí đánh giá sức khỏe của Piotroski hoàn toàn bằng Excel Logic.
3. Chấm điểm rủi ro: Sàng lọc nhanh các doanh nghiệp đang có nguy cơ xói mòn tài chính (High-Risk) và phát hiện các doanh nghiệp có nền tảng định giá rẻ hiệu quả (Value Stocks).

## 📊 Mô tả Dữ liệu (Dataset)
- **Quy mô:** 256 công ty niêm yết và chưa niêm yết thuộc phân ngành hàng tiêu dùng/bán lẻ tại thời điểm 2020–2025.
- **Tiêu chuẩn dữ liệu:** Bóc tách các nghiệp vụ nguồn: Tỷ suất sinh lời (ROA), Lưu chuyển tiền thuần từ hoạt động kinh doanh (CFO), Đòn bẩy (Leverage), Biên lợi nhuận Gộp.

## 🏗 Kiến trúc Mô hình (Excel/Python Model Architecture)
- **Engine Excel:** Khai thác sức mạnh của `Power Query`, Dynamic Arrays và các hàm lookup phức tạp (`XLOOKUP`, `INDEX-MATCH`, `IFERROR`) để tự động mapping BCTC của 256 doanh nghiệp. Các Sheet được chia lớp: `[Raw Data] -> [Items Mapping] -> [YoY Ratios] -> [Piotroski Score]`.
- **Pipeline Python (Backtesting):** Ứng dụng Python (Pandas, SciPy, Matplotlib) để thu thập lịch sử giá đóng cửa, tính toán lợi nhuận (Return) và thực hiện kiểm định thống kê Bootstrapping / T-test nhằm đánh giá Alpha của danh mục đạt điểm F-Score >= 7 trên thực tế đầu tư.

## 📸 Giao diện & Trực quan hóa (Screenshots)

### 1. Dashboard Đánh giá Piotroski F-Score (Excel)
Giao diện trực quan cho phép tra cứu nhanh sức khỏe tài chính và điểm số Piotroski cấu thành của từng doanh nghiệp qua các năm.
![Piotroski F-Score Dashboard](reports/screenshots/fscore_dashboard.png)

### 2. Hệ thống Database & Mapping Công thức (Excel)
Minh họa hệ thống xử lý sử dụng các hàm tham chiếu phức tạp (XLOOKUP, INDEX-MATCH) để làm sạch và tự động hóa dữ liệu.
![Excel Database & Formulas](reports/screenshots/excel_formulas.png)
*(Lưu ý: Bạn nhớ chụp 1 bức ảnh thấy rõ thanh công thức và lưu với tên `excel_formulas.png` vào folder `reports/screenshots/` nhé)*

### 3. Phân tích Xu hướng & Rủi ro ngành Bán lẻ (Python Visualization)
Trực quan hóa sự dịch chuyển sức khỏe tài chính và phân bổ rủi ro tín dụng của 256 doanh nghiệp thông qua Python (Matplotlib/Seaborn).

**Phân phối Điểm số F-Score toàn ngành (2022-2025)**
![F-Score Histogram](reports/fscore_results/01_Histogram_KyQuy_v3.png)

**Tỷ trọng Doanh nghiệp theo Nhóm rủi ro**
![F-Score Stacked Bar](reports/fscore_results/02_StackedBar_Groups_v3.png)

## 💡 Tiêu chí Đánh giá Lõi (Core Scoring Logic)
Hệ thống sử dụng các phép toán điều kiện hóa 9 rào cản tài chính độc lập (Pass = 1, Fail = 0):
1. **Khả năng sinh lời (Profitability):** Lợi nhuận gộp dương, Dòng tiền HĐKD (CFO) dương, CFO lớn hơn ROA (chặn thủ thuật Accruals).
2. **Đòn bẩy & Thanh khoản (Leverage & Liquidity):** Nợ dài hạn giảm, Hệ số thanh khoản ngắn hạn tăng, Không phát hành thêm cổ phiếu làm pha loãng vốn.
3. **Hiệu quả Hoạt động (Efficiency):** Biên lợi nhuận gộp tăng YoY, Vòng quay tài sản tăng YoY.

##  🚀 Thành tựu & Kỹ năng Ứng dụng (Key Achievements / Applied Skills)
- **Năng lực xử lý dữ liệu Tài chính quy mô lớn:** Đã bẻ gãy cấu trúc BCTC rời rạc thành các Variables chạy tự động, đối phó thành công với các sự cố thiếu hụt dữ liệu kế toán đặc thù của doanh nghiệp Việt (ví dụ: thiếu Cashflow Statement hoặc ngoại lệ chia cho 0).
- **Tư duy Logic & Excel Nâng cao:** Xây dựng thành công Workbook kiến trúc Modular an toàn, không sinh lỗi vòng (Circular References) hay `#REF!`, tối ưu hoá thời gian xử lý so với cách liên kết VLOOKUP truyền thống.
- **Phân tích Rủi ro tín dụng (Risk Analytics):** Ứng dụng hệ thống vào môi trường thực tiễn, có khả năng sàng lọc và nhận diện trước các công ty lâm vào biến cố dòng tiền hoặc có "Chất lượng lợi nhuận" (Earnings Quality) ảo nảy sinh từ bút toán dồn tích (Accruals).

## 💼 Tính Ứng dụng Tiềm năng (Use Cases)
- **Credit Approval / Risk Analysis:** Cung cấp công cụ Quantitative Screening ban đầu hỗ trợ quyết định cấp hạn mức tín dụng doanh nghiệp do các ngân hàng thương mại thẩm định.
- **Financial/Investment Analysis:** Xây dựng danh sách theo dõi (Watchlist) các cổ phiếu Value investing an toàn trên sàn chứng khoán (HOSE, HNX, UPCOM).

---
*Phát triển bởi Huy Nguyễn*

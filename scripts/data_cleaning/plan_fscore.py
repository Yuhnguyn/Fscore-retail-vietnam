import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("--- KIỂM TRA DỮ LIỆU ---")
# 1. Đọc dữ liệu
try:
    df_fscore = pd.read_excel('Consumergoods_FS (1).xlsx', sheet_name='Score', header=1)
    df_update = pd.read_csv('Consumergoods_FS(Update).csv', header=1) 
    print("Đọc dữ liệu thành công")
    print(f"Kích thước Fscore: {df_fscore.shape}")
    print(f"Kích thước Update: {df_update.shape}")
except Exception as e:
    print(f"Lỗi đọc dữ liệu: {e}")
    exit()

# 2. Xử lý cột Update sang dạng số (lọc khoảng trắng, dấu phẩy)
if 'CFA18_25' in df_update.columns:
    df_update['CFA18_25'] = df_update['CFA18_25'].astype(str).str.replace(',', '').str.strip().replace('nan', np.nan).apply(pd.to_numeric, errors='coerce')

# 3. Lọc mã lỗi do CFA18_25 bị thiếu hoặc = 0
missing_cfa18_mask = df_update['CFA18_25'].isna() | (df_update['CFA18_25'] == 0)
missing_tickers = df_update[missing_cfa18_mask]['Ticker'].tolist()

print(f"\nSố lượng mã cổ phiếu bị loại do thiếu CFA18 năm 2025: {len(missing_tickers)}")

# Mặc định BSA67 = 0 nếu thiếu mà các chỉ tiêu khác (điển hình CFA18) vẫn có (Đã được xử lý gián tiếp vì ta chỉ chặn bằng CFA18)
df_valid_fscore = df_fscore[~df_fscore['Ticker'].isin(missing_tickers)].copy()
print(f"Số lượng mã cổ phiếu hợp lệ còn lại để phân tích: {len(df_valid_fscore)}")

# 4. Phân tích chỉ số F-score
score_cols = ['Fscore_22', 'Fscore_23', 'Fscore_24', 'Fscore_25']
df_valid_fscore[score_cols] = df_valid_fscore[score_cols].apply(pd.to_numeric, errors='coerce')

print("\n--- THỐNG KÊ MÔ TẢ F-SCORE 2022-2025 ---")
print(df_valid_fscore[score_cols].describe().round(2))

# 5. Phân loại
def fscore_group(x):
    if pd.isna(x): return 'N/A'
    if x >= 7: return 'Tốt (7-9)'
    elif x >= 4: return 'TB (4-6)'
    else: return 'Yếu (0-3)'

for c in score_cols:
    df_valid_fscore[f"{c}_Group"] = df_valid_fscore[c].apply(fscore_group)

print("\n--- PHÂN PHỐI F-SCORE THEO NHÓM NĂM 2025 ---")
print(df_valid_fscore['Fscore_25_Group'].value_counts())

# Chuẩn bị file kế hoạch bằng markdown
with open('fscore_analysis_plan.md', 'w') as f:
    f.write("# Kế hoạch phân tích Dữ liệu F-Score (2022 - 2025)\n\n")
    f.write("## 1. Loại bỏ dữ liệu nhiễu/thiếu\n")
    f.write("- Đọc dữ liệu từ file `Consumergoods_FS(Update).csv`.\n")
    f.write(f"- Đã phát hiện và loại bỏ **{len(missing_tickers)}** mã cổ phiếu không có dữ liệu CFA18 năm 2025.\n")
    f.write(f"- Số lượng mã cổ phiếu hợp lệ đưa vào phân tích: **{len(df_valid_fscore)}** mã.\n")
    f.write("- Quy tắc: Nếu thiếu `BSA67_25` nhưng không thiếu `CFA18_25`, mặc định `BSA67_25 = 0` và tiếp tục giữ lại mã cổ phiếu đó.\n\n")
    
    f.write("## 2. Kế hoạch trực quan hóa dữ liệu\n")
    f.write("Chúng ta sẽ sử dụng thư viện `matplotlib` và `seaborn` để tạo các biểu đồ sau giúp minh họa chi tiết kết quả F-score.\n\n")
    
    f.write("### 2.1. Biểu đồ phân phối điểm F-score (Histogram/KDE)\n")
    f.write("- **Biểu đồ:** Histogram hoặc đường cong tỉ trọng (KDE) của điểm số F-Score từ 0 đến 9.\n")
    f.write("- **Ý nghĩa:** Cho thấy điểm số tập trung nhiều ở ngưỡng nào mỗi năm (2022-2025). So sánh tổng thể sức khỏe tài chính giữa các năm.\n\n")
    
    f.write("### 2.2. Biểu đồ Boxplot F-Score qua các năm\n")
    f.write("- **Biểu đồ:** Biểu đồ hộp (Boxplot) thể hiện F-Score của ngành hàng tiêu dùng từ năm 2022 đến 2025.\n")
    f.write("- **Ý nghĩa:** Trực quan hóa giá trị trung vị, khoảng tứ phân vị và dễ dàng phát hiện xu hướng tăng/giảm sức khỏe trung bình chung của ngành, cùng với các doanh nghiệp ngoại lai (Outliers).\n\n")
    
    f.write("### 2.3. Biểu đồ cột phân chia nhóm rủi ro (Bar Chart)\n")
    f.write("- **Biểu đồ:** Bar Chart xếp chồng (Stacked Bar) hoặc cụm (Grouped Bar) theo 3 phân lớp Piotroski:\n")
    f.write("  - Nhóm Tốt (Điểm 7-9): Tình hình tài chính khỏe mạnh.\n")
    f.write("  - Nhóm Trung bình (Điểm 4-6): Tình hình tài chính bình thường.\n")
    f.write("  - Nhóm rủi ro/Yếu (Điểm 0-3): Tình hình tài chính yếu kém.\n")
    f.write("- **Ý nghĩa:** Nắm bắt tỉ trọng các công ty đang ở trạng thái an toàn hay nguy hiểm thay đổi như thế nào sau 4 năm.\n\n")
    
    f.write("### 2.4. Biểu đồ xu hướng (Line Chart) top thay đổi F-score mạnh nhất\n")
    f.write("- **Biểu đồ:** Line Chart theo dõi diễn biến điểm số F-score của top các công ty nổi bật (tăng mạnh nhất và giảm mạnh nhất).\n")
    f.write("- **Ý nghĩa:** Tìm ra các công ty phục hồi ngoạn mục hoặc suy sụp bất thường từ 2022 - 2025.\n\n")

    f.write("### 2.5. Heatmap ma trận chuyển trạng thái\n")
    f.write("- **Biểu đồ:** Heatmap (Ma trận nhiệt).\n")
    f.write("- **Ý nghĩa:** Xem sự tương quan F-Score giữa các năm, hoặc đo lường tỉ lệ doanh nghiệp chuyển từ mức độ (ví dụ) 'Trung bình' năm 2024 sang mức 'Tốt' hoặc 'Yếu' năm 2025.\n")

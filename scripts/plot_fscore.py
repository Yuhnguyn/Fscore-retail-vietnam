import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import matplotlib.ticker as ticker

# Thiết lập font chữ tiếng Việt cơ bản cho đồ thị matplotlib
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica', 'DejaVu Sans']

# Tạo thư mục nếu chưa tồn tại
output_dir = 'fscore_results'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

print("Đang đọc và xử lý dữ liệu...")
# 1. Đọc dữ liệu
df_fscore = pd.read_excel('Consumergoods_FS (1).xlsx', sheet_name='Score', header=1)
df_update = pd.read_csv('Consumergoods_FS(Update).csv', header=1)

# Xử lý chuỗi số thành kiểu float
if 'CFA18_25' in df_update.columns:
    df_update['CFA18_25'] = df_update['CFA18_25'].astype(str).str.replace(',', '').str.strip().replace('nan', np.nan).apply(pd.to_numeric, errors='coerce')

# 2. Lọc mã lỗi do CFA18_25 bị thiếu hoặc = 0
missing_cfa18_mask = df_update['CFA18_25'].isna() | (df_update['CFA18_25'] == 0)
missing_tickers = df_update[missing_cfa18_mask]['Ticker'].tolist()

# Lọc df_fscore chuẩn bị đưa vào tính toán
df = df_fscore[~df_fscore['Ticker'].isin(missing_tickers)].copy()
score_cols = ['Fscore_22', 'Fscore_23', 'Fscore_24', 'Fscore_25']
df[score_cols] = df[score_cols].apply(pd.to_numeric, errors='coerce')


### BIỂU ĐỒ 1: HISTOGRAM PHÂN PHỐI ĐIỂM F-SCORE QUA CÁC NĂM ###
print("Đang vẽ Biểu đồ 1: Phân phối điểm F-score...")
fig, axes = plt.subplots(2, 2, figsize=(14, 10), sharex=True, sharey=True)
fig.suptitle('Phân Phối Điểm F-Score Ngành Hàng Tiêu Dùng (2022 - 2025)', fontsize=18, fontweight='bold', y=0.98)
axes = axes.flatten()
colors = ['#4A90E2', '#50E3C2', '#F5A623', '#D0021B']

for i, col in enumerate(score_cols):
    sns.histplot(data=df, x=col, bins=10, kde=True, ax=axes[i], color=colors[i], stat="density", edgecolor='white', linewidth=1.2)
    axes[i].set_title(f'Năm 20{col[-2:]}', fontsize=14, fontweight='bold', pad=10)
    axes[i].set_xlabel('Điểm F-Score', fontsize=12)
    axes[i].set_ylabel('Mật độ', fontsize=12)
    axes[i].xaxis.set_major_locator(ticker.MultipleLocator(1))
    axes[i].grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(os.path.join(output_dir, '01_Histogram_KyQuy.png'), dpi=300, bbox_inches='tight')
plt.close()


### BIỂU ĐỒ 2: STACKED BAR CHART PHÂN LOẠI NHÓM ĐIỂM ###
print("Đang vẽ Biểu đồ 2: Tỉ lệ các nhóm F-score...")
def fscore_group(x):
    if pd.isna(x): return 'N/A'
    if x >= 7: return 'Group C: Excellent (7-9)'
    elif x >= 4: return 'Group B: Average (4-6)'
    else: return 'Group A: Weak (0-3)'

for c in score_cols:
    df[f"{c}_Group"] = df[c].apply(fscore_group)

# Tạo bảng tần số group theo year
group_counts = []
for c in score_cols:
    counts = df[f"{c}_Group"].value_counts().to_dict()
    counts['Year'] = f'20{c[-2:]}'
    group_counts.append(counts)

df_group = pd.DataFrame(group_counts).set_index('Year').fillna(0)
# Bỏ cột N/A nếu có
if 'N/A' in df_group.columns:
    df_group = df_group.drop(columns=['N/A'])
    
# Chuyển về tỉ lệ %
df_perc = df_group.div(df_group.sum(axis=1), axis=0) * 100
# Sắp xếp lại thứ tự cột cho hợp lí: Yếu -> TB -> Tốt
cols_order = ['Group A: Weak (0-3)', 'Group B: Average (4-6)', 'Group C: Excellent (7-9)']
df_perc = df_perc[[c for c in cols_order if c in df_perc.columns]]

# Vẽ biểu đồ stacked bar %
ax = df_perc.plot(kind='bar', stacked=True, figsize=(10, 7), width=0.6,
             color=['#e74c3c', '#f1c40f', '#2ecc71'])

plt.title('Tỉ Trọng Phân Lớp F-Score Giai Đoạn 2022 - 2025 (%)', fontsize=16, fontweight='bold', pad=15)
plt.ylabel('Phần trăm (%)', fontsize=12)
plt.xlabel('Năm', fontsize=12)
plt.xticks(rotation=0, fontsize=11)
plt.legend(title='Phân nhóm', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=11)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Hiển thị số % vào trong cột
for c in ax.containers:
    ax.bar_label(c, fmt='%.1f%%', label_type='center', fontweight='bold', color='black', fontsize=10)
    
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '02_StackedBar_Groups.png'), dpi=300, bbox_inches='tight')
plt.close()


### BIỂU ĐỒ 3: BOXPLOT ###
print("Đang vẽ Biểu đồ 3: Boxplot độ phân tán...")
# Chuyển đổi Data cho dễ vẽ bằng seaborn
df_melt = df[['Ticker'] + score_cols].melt(id_vars='Ticker', var_name='Year', value_name='Score')
df_melt['Year'] = df_melt['Year'].apply(lambda x: f'20{x[-2:]}')
df_melt = df_melt.dropna(subset=['Score'])

plt.figure(figsize=(10, 6))
sns.boxplot(x='Year', y='Score', data=df_melt, palette='Set2', width=0.5, linewidth=1.5, fliersize=5)
sns.stripplot(x='Year', y='Score', data=df_melt, color='black', alpha=0.3, size=3, jitter=True) # Điểm dữ liệu
plt.title('Độ Phân Tán F-Score Nghành Hàng Tiêu Dùng (2022-2025)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Năm', fontsize=12)
plt.ylabel('F-Score', fontsize=12)
plt.yticks(range(0, 10))
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '03_Boxplot_FScore.png'), dpi=300, bbox_inches='tight')
plt.close()


### BIỂU ĐỒ 4: DUMBBELL PLOT TOP BIẾN ĐỘNG MẠNH NHẤT (2022 - 2025) ###
print("Đang vẽ Biểu đồ 4: Điểm Fscore biến động mạnh nhất...")
# Tính biến động
df['Diff_22_25'] = df['Fscore_25'] - df['Fscore_22']
df_valid_diff = df.dropna(subset=['Fscore_22', 'Fscore_25'])

# Top 10 mã cổ phiếu TĂNG ĐIỂM F-score mạnh nhất
top_increase = df_valid_diff.nlargest(10, 'Diff_22_25')
# Top 10 mã cổ phiếu SUY GIẢM F-score mạnh nhất
top_decrease = df_valid_diff.nsmallest(10, 'Diff_22_25')

top_movers = pd.concat([top_increase, top_decrease]).sort_values(by='Diff_22_25', ascending=True)

plt.figure(figsize=(12, 10))
# Vẽ đường màu xám ở giữa kéo dài từ min tới max của mỗi mã
plt.hlines(y=top_movers['Ticker'], xmin=top_movers['Fscore_22'], xmax=top_movers['Fscore_25'], 
           color='grey', alpha=0.4, linewidth=3)
           
# Mark năm 2022 và 2025
plt.scatter(top_movers['Fscore_22'], top_movers['Ticker'], color='black', s=100, label='2022')
# Dùng màu tuỳ thuộc chiều tăng giảm cho đẹp
colors = ['#2ecc71' if diff > 0 else '#e74c3c' for diff in top_movers['Diff_22_25']]
plt.scatter(top_movers['Fscore_25'], top_movers['Ticker'], color=colors, s=150, zorder=3, label='2025')

plt.title('Top 10 CP Tăng và Giảm F-Score Cạnh Tranh Nhất (2022 vs 2025)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('F-Score', fontsize=12)
plt.xticks(range(0, 10))
plt.grid(axis='x', linestyle='--', alpha=0.5)

# Trick tạo legend màu xanh đỏ cho người dùng hiểu dễ
import matplotlib.patches as mpatches
red_patch = mpatches.Patch(color='#e74c3c', label='Năm 2025 (Giảm so với 2022)')
green_patch = mpatches.Patch(color='#2ecc71', label='Năm 2025 (Tăng so với 2022)')
black_patch = mpatches.Patch(color='black', label='Năm 2022')
plt.legend(handles=[black_patch, green_patch, red_patch], loc='lower right', framealpha=1)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '04_Dumbell_TopMovers.png'), dpi=300, bbox_inches='tight')
plt.close()


### BIỂU ĐỒ 5: HEATMAP CHUYỂN TRẠNG THÁI (2024 VÀ 2025) ###
print("Đang vẽ Biểu đồ 5: Heatmap chuyển trạng thái 2024 -> 2025...")
# Lấy ma trận tần suất giữa nhóm điểm 2024 và 2025
df_trans = pd.crosstab(df['Fscore_24_Group'], df['Fscore_25_Group'], normalize='index', margins=False) * 100

plt.figure(figsize=(8, 6))
# Cấu hình màu cho dễ nhìn (Xanh dương đậm là khả năng cao xảy ra)
sns.heatmap(df_trans, annot=True, fmt=".1f", cmap="Blues", 
            cbar_kws={'label': 'Tỉ lệ (%) chuyển đổi'}, annot_kws={"size": 12, "weight": "bold"})

plt.title('Ma Trận Chuyển Đổi Vùng Sức Khoẻ F-Score (2024 -> 2025)', fontsize=14, fontweight='bold', pad=15)
plt.ylabel('Tình trạng Năm 2024', fontsize=12)
plt.xlabel('Tình trạng Năm 2025', fontsize=12)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '05_Heatmap_Transition.png'), dpi=300, bbox_inches='tight')
plt.close()

# Cuối cùng lưu lại 2 tập file CSV sạch
valid_output_file = os.path.join(output_dir, 'FScore_Clean_2022_2025.csv')
df.to_csv(valid_output_file, index=False)

print("\nHOÀN THÀNH !!!")
print(f"Đã lưu các biểu đồ vào thư mục: {os.path.abspath(output_dir)}")
print(f"Đã lưu bản FScore sạch (loại {len(missing_tickers)} mã) tại: {valid_output_file}")

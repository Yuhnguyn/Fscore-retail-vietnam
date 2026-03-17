import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import matplotlib.ticker as ticker

# Thiết lập font chữ tiếng Việt cơ bản cho đồ thị matplotlib
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica', 'DejaVu Sans']

output_dir = 'fscore_results'
df_fscore = pd.read_excel('Consumergoods_FS (1).xlsx', sheet_name='Score', header=1)
df_update = pd.read_csv('Consumergoods_FS(Update).csv', header=1)

if 'CFA18_25' in df_update.columns:
    df_update['CFA18_25'] = df_update['CFA18_25'].astype(str).str.replace(',', '').str.strip().replace('nan', np.nan).apply(pd.to_numeric, errors='coerce')

missing_cfa18_mask = df_update['CFA18_25'].isna() | (df_update['CFA18_25'] == 0)
missing_tickers = df_update[missing_cfa18_mask]['Ticker'].tolist()

df = df_fscore[~df_fscore['Ticker'].isin(missing_tickers)].copy()
score_cols = ['Fscore_22', 'Fscore_23', 'Fscore_24', 'Fscore_25']
df[score_cols] = df[score_cols].apply(pd.to_numeric, errors='coerce')

### BIỂU ĐỒ 3: BOXPLOT ###
print("Đang vẽ lại Biểu đồ 3: Boxplot độ phân tán...")
df_melt = df[['Ticker'] + score_cols].melt(id_vars='Ticker', var_name='Year', value_name='Score')
df_melt['Year'] = df_melt['Year'].apply(lambda x: f'20{x[-2:]}')
df_melt = df_melt.dropna(subset=['Score'])

plt.figure(figsize=(10, 6))
sns.boxplot(x='Year', y='Score', data=df_melt, palette='Set2', width=0.5, linewidth=1.5, fliersize=5)
sns.stripplot(x='Year', y='Score', data=df_melt, color='black', alpha=0.3, size=3, jitter=True) 
plt.title('Độ Phân Tán F-Score Nghành Hàng Tiêu Dùng (2022-2025)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Năm', fontsize=12)
plt.ylabel('F-Score', fontsize=12)
plt.yticks(range(0, 10))
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '03_Boxplot_FScore.png'), dpi=300, facecolor='white', bbox_inches='tight')
plt.close()
print("Sửa lỗi thành công 03_Boxplot_FScore.png!")

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
Path('outputs').mkdir(exist_ok=True)
df=pd.read_csv('data/web_traffic.csv')
print(df.describe(include='all'))
df.to_csv('data/cleaned_web_traffic.csv',index=False)
df.groupby('Page')['PageViews'].sum().plot(kind='bar')
plt.title('Page Views by Page')
plt.tight_layout();plt.savefig('outputs/page_views.png');plt.close()
(df['ExitPage'].value_counts()).plot(kind='pie',autopct='%1.1f%%')
plt.ylabel('');plt.savefig('outputs/dropoff.png');plt.close()
with open('outputs/report.txt','w') as f:
 f.write('Summary\nMost visited pages and exit distribution generated.')
print('Analysis completed.')
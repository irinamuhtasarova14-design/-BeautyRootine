import pandas as pd
import matplotlib.pyplot as plt

#1

df_market = pd.read_csv('market_data.csv', encoding='utf-8')
df_market.columns = df_market.columns.str.strip()

years = df_market['Год'].astype(str).tolist()
values = df_market['Объем_млрд_руб'].tolist()

plt.figure(figsize=(8, 4))

plt.plot(years[:3], values[:3], marker='o', color='purple', linewidth=3, markersize=8, label='Фактические данные')
plt.plot(years[2:], values[2:], marker='o', color='purple', linewidth=3, markersize=8, linestyle='--', label='Прогноз')

for i, v in enumerate(values):
    plt.text(i, v + 20, f'{int(v)}', ha='center', fontweight='bold', color='black')

plt.title('Динамика объема рынка косметики в РФ (млрд руб.)')
plt.xlabel('Год')
plt.ylabel('Млрд рублей')
plt.ylim(800, 1450)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.show()


df_korea = pd.read_csv('korea_import.csv', encoding='utf-8')
df_korea.columns = df_korea.columns.str.strip()

plt.figure(figsize=(8, 4))
plt.plot(df_korea['Период'].astype(str), df_korea['Всего_млн_уходовые_средства'],
         marker='o', color='green', linewidth=3, markersize=8)

for i, v in enumerate(df_korea['Всего_млн_уходовые_средства']):
    plt.text(i, v + 5, f'{v}', ha='center', fontweight='bold')

plt.title('Импорт уходовой косметики из Южной Кореи (млн)')
plt.xlabel('Год')
plt.ylabel('Миллионы')
plt.ylim(280, 360)
plt.grid()
plt.show()

#2
df = pd.read_csv('skincare_survey.csv', sep=',', encoding='utf-8')
df.columns = df.columns.str.strip().str.replace('\ufeff', '')

budget_counts = df['Бюджет_в_месяц(руб)'].value_counts()

plt.figure(figsize=(8, 4))
bars = plt.bar(budget_counts.index, budget_counts.values, color='pink', edgecolor='black')
for bar in bars:
    yval = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        yval + 0.5,
        f'{int(yval)}',
        ha='center', va='bottom',
        fontweight='bold', fontsize=12
    )
plt.title('Бюджет на уход в месяц')
plt.xlabel('Бюджет (руб.)')
plt.ylabel('Количество человек')
plt.show()



skin_counts = df['Тип_кожи'].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(skin_counts.values, labels=skin_counts.index, autopct='%1.0f%%', startangle=90)
plt.title('Распределение по типу кожи')
plt.show()
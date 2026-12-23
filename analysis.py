import pandas as pd
import matplotlib.pyplot as plt

df_macro = pd.read_csv('data/market_data.csv', encoding='utf-8')
df_survey = pd.read_csv('data/skincare_survey.csv', encoding='utf-8')
df_products = pd.read_csv('data/products_catalog.csv', encoding='utf-8')

# 1. Рынок косметики за последние 30 лет
plt.figure(figsize=(9, 4.5))
plt.plot(df_macro['Год'][:-1], df_macro['Объем_рынка_РФ_млрд_руб'][:-1],
         marker='o', markersize=4, color='purple', linewidth=2.5, label='Фактические данные (1996–2025)')
plt.plot(df_macro['Год'][-2:], df_macro['Объем_рынка_РФ_млрд_руб'][-2:],
         marker='o', markersize=6, color='purple', linewidth=2.5, linestyle='--', label='Прогноз на 2026 г.')

for idx in list((0, 19, 29, 30)):
    year = df_macro['Год'].iloc[idx]
    val = df_macro['Объем_рынка_РФ_млрд_руб'].iloc[idx]
    plt.text(year, val + 35, f'{int(val)}', ha='center', fontweight='bold', fontsize=9)

plt.title('Динамика объема рынка косметики и парфюмерии в РФ (1996–2026, млрд руб.)', fontweight='bold')
plt.xlabel('Год')
plt.ylabel('Объем рынка, млрд руб.')
plt.ylim(0, 1450)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('data/1_market_rf.png', dpi=300)
plt.show()

# 2. Импорт из Кореи
plt.figure(figsize=(9, 4.5))
plt.plot(df_macro['Год'], df_macro['Импорт_Корея_млн_USD'],
         marker='s', markersize=4, color='green', linewidth=2.5, label='Импорт из Южной Кореи (млн $)')

for idx in list((0, 19, 29, 30)):
    year = df_macro['Год'].iloc[idx]
    val = df_macro['Импорт_Корея_млн_USD'].iloc[idx]
    plt.text(year, val + 10, f'${val:.0f}', ha='center', fontweight='bold', fontsize=9)

plt.title('Рост импорта уходовой косметики из Южной Кореи в РФ (1996–2026, млн $)', fontweight='bold')
plt.xlabel('Год')
plt.ylabel('Объем импорта, млн долларов США ($)')
plt.ylim(0, 390)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('data/2_korea_import.png', dpi=300)
plt.show()

# 3. Онлайн продажи и cruelty-free
plt.figure(figsize=(9, 4.5))
plt.plot(df_macro['Год'], df_macro['Доля_онлайн_продаж_проц'],
         marker='o', markersize=4, color='royalblue', linewidth=2.5, label='Доля онлайн-продаж косметики (%)')
plt.plot(df_macro['Год'], df_macro['Доля_CrueltyFree_проц'],
         marker='^', markersize=4, color='teal', linewidth=2.5, label='Доля этичных брендов Cruelty-Free (%)')

plt.title('Динамика цифровизации рынка и спроса на этичную косметику (1996–2026, %)', fontweight='bold')
plt.xlabel('Год')
plt.ylabel('Доля на рынке (%)')
plt.ylim(0, 55)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('data/3_trends_online.png', dpi=300)
plt.show()

# 4. Ежемесячный бюджет опрашиваемых
budget_order = ['до 1000', '1000-3000', '3000-5000', 'более 5000']
budget_counts = df_survey['Бюджет_руб'].value_counts().reindex(budget_order)

plt.figure(figsize=(8, 4.5))
bars = plt.bar(budget_counts.index, budget_counts.values, color='pink', edgecolor='black', width=0.55)
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.8, f'{int(yval)} чел. ({int(yval)}%)',
             ha='center', va='bottom', fontweight='bold', fontsize=10)

plt.title('Распределение ежемесячного бюджета на уход (N = 100)', fontweight='bold')
plt.xlabel('Бюджет в месяц, руб.')
plt.ylabel('Количество респондентов, чел.')
plt.ylim(0, 54)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('data/4_survey_budget.png', dpi=300)
plt.show()

# 5. Распределение по типу кожи
skin_counts = df_survey['Тип_кожи'].value_counts()

plt.figure(figsize=(6.5, 6.5))
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#c2c2f0']
plt.pie(skin_counts.values, labels=skin_counts.index, autopct='%1.0f%%',
        startangle=90, colors=colors)
plt.title('Распределение респондентов по типу кожи (N = 100)', fontweight='bold')
plt.tight_layout()
plt.savefig('data/5_survey_skin.png', dpi=300)
plt.show()

features = {
    'Готовы использовать сервис': (df_survey['Готов_использовать'] == 'Да').sum(),
    'Покупают косметику онлайн': (df_survey['Покупает_онлайн'] == 'Да').sum(),
    'Испытывают проблему выбора': (df_survey['Проблема_выбора'] == 'Да').sum(),
    'Интерес к российской косметике': (df_survey['Интерес_РФ'] == 'Да').sum(),
    'Важен параметр Cruelty-Free': (df_survey['Важен_CrueltyFree'] == 'Да').sum(),
    'Интерес к корейской косметике': (df_survey['Интерес_Корея'] == 'Да').sum(),
}

plt.figure(figsize=(9, 4.8))
bars_h = plt.barh(list(features.keys()), list(features.values()), color='mediumpurple', edgecolor='black')
for bar in bars_h:
    xval = bar.get_width()
    plt.text(xval + 1.2, bar.get_y() + bar.get_height() / 2, f'{int(xval)}%',
             va='center', fontweight='bold', fontsize=10)

# 6. Востребованность функций и фильтров
plt.title('Востребованность функций и фильтров сервиса среди аудитории (N = 100)', fontweight='bold')
plt.xlabel('Доля респондентов, ответивших «Да» (%)')
plt.xlim(0, 108)
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('data/6_survey_features.png', dpi=300)
plt.show()

#7 Распределение цен в каталоге продукта

median_price = df_products['price'].median()

plt.figure(figsize=(8.5, 4.5))
plt.hist(df_products['price'], bins=6, color='skyblue', edgecolor='black', alpha=0.85)
plt.axvline(median_price, color='red', linestyle='--', linewidth=2, label=f'Медианная цена: {int(median_price)} руб.')

plt.title('Распределение цен косметических средств в каталоге сервиса (N = 30)', fontweight='bold')
plt.xlabel('Цена товара, руб.')
plt.ylabel('Количество товаров, шт.')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('data/7_products_price.png', dpi=300)
plt.show()

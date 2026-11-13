import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('skincare_survey.csv', sep=',', encoding='utf-8')
df.columns = df.columns.str.strip().str.replace('\ufeff', '')


budget_counts = df['Бюджет_в_месяц(руб)'].value_counts()

plt.figure(figsize=(8, 4))
plt.bar(budget_counts.index, budget_counts.values, color='pink', edgecolor='black')
plt.title('Бюджет на уход в месяц')
plt.xlabel('Бюджет (руб.)')
plt.ylabel('Количество человек')
plt.show()



skin_counts = df['Тип_кожи'].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(skin_counts.values, labels=skin_counts.index, autopct='%1.0f%%', startangle=90)
plt.title('Распределение по типу кожи')
plt.show()
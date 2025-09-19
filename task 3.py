import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#DataFrame
data = {
    'Товар': ['Яблоки', 'Бананы', 'Груши', 'Яблоки', 'Бананы', 'Груши', 'Яблоки'],
    'Цена': [50, 70, np.nan, 55, 65, 90, 60],
    'Количество': [100, 150, 200, -50, 3000, 120, 200]
}

df = pd.DataFrame(data)

# Пропуски
median_price = df['Цена'].median()
df['Цена'] = df['Цена'].fillna(median_price)

# выбросы
df = df[(df['Количество'] >= 1) & (df['Количество'] <= 1000)]

#  Общая стоимость
df['Общая_стоимость'] = df['Цена'] * df['Количество']

# Выручка
revenue_by_product = df.groupby('Товар')['Общая_стоимость'].sum().reset_index()

# Диаграмма
plt.figure(figsize=(10, 6))
plt.bar(revenue_by_product['Товар'], revenue_by_product['Общая_стоимость'], color=['#FFD700', '#FFA500', '#FF6347'])
plt.title('Выручка по товарам', fontsize=14)
plt.xlabel('Товар', fontsize=12)
plt.ylabel('Выручка, руб.', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
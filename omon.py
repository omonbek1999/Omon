import numpy as np
import pandas as pd

# Tasodifiy ma'lumotlar yaratamiz
data = {
    'ID': np.arange(1, 11),  # 1 dan 10 gacha raqamlar
    'Age': np.random.randint(18, 65, 10),  # 18 dan 65 gacha tasodifiy yoshlar
    'Salary': np.random.randint(30000, 120000, 10)  # 30,000 dan 120,000 gacha tasodifiy maoshlar
}

# DataFrame yaratamiz
df = pd.DataFrame(data)

# Ma'lumotlar bilan ishlash
print("Birinchi 5 qator:")
print(df.head())

# O'rtacha yosh va o'rtacha maoshni hisoblash
average_age = df['Age'].mean()
average_salary = df['Salary'].mean()

print("\nO'rtacha yosh:", average_age)
print("O'rtacha maosh:", average_salary)

# Ma'lumotlarni tartiblash
sorted_df = df.sort_values(by='Salary', ascending=False)

print("\nMaosh bo'yicha eng yuqori tartibda:")
print(sorted_df)

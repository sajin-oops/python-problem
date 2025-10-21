import matplotlib.pyplot as plt
import pandas as pd
data = {
    'Name':["Sajin","Abishek","Sky"],
    "Age":[22,18,24],
    "Income":[3000,4000,2000]
}
df = pd.DataFrame(data)
print(data)

correlation = df['Age'].corr(df['Income'])
print(f"The correlation between age and income is: {correlation}")

'''
O/P

{'Name': ['Sajin', 'Abishek', 'Sky'], 'Age': [22, 18, 24], 'Income': [3000, 4000, 2000]}
The correlation between age and income is: -0.9819805060619656
'''

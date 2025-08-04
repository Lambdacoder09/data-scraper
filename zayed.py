import pandas as pd



df = pd.DataFrame({
    'Name': ['Zayed', 'Ali', 'Neha'],
    'Age': [25, 30, 28]
})

print(df[0:2])  # Slicing rows like a list

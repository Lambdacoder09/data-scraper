import pandas as pd
student_data = {
    'Name': ['Zayed', 'Ali', 'Neha', None, 'Ali'],
    'Age': [25, 30, None, 28, 30],
    'maths_Marks': [88, 92, 79, 88, 92],
    'physics_Marks': [85, 90, 75, 80, 90],
    'City': ['Dehradun', 'Delhi', 'Mumbai', 'Delhi', 'Delhi'],
}

df = pd.DataFrame(student_data)
df.set_index('Name', inplace=True)
#sum of marks of each student
df['Total_Marks'] = df[['maths_Marks', 'physics_Marks']].sum(axis=1)
print(df['Total_Marks'])
#o	Export to Excel/CSV.
df.to_csv('student_data.csv')

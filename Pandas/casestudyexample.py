import pandas as pd

data = {
    'Name': ['Atharv', 'Rahul', 'Priya', 'Sneha', 'Amit'],
    'Department': ['MCA', 'BCA', 'MCA', 'BCA', 'MCA'],
    'Python': [85, 70, 92, None, 65],
    'Java': [80, 75, 88, 60, None],
    'DBMS': [90, 65, 95, 70, 55],
    'Attendance': [90, 75, 95, 80, 60]
}

df = pd.DataFrame(data)

print(df)
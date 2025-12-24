#dictionary
students=[{'Name': 'Arnav', 'Branch': 'CSE'},
{'Name': 'Amit', 'Branch': 'ELE'},
{'Name': 'Arpit', 'Branch': 'CSE'},
{'Name': 'Jasmeet', 'Branch': 'CSE'},
{'Name': 'Mahesh', 'Branch': 'CSE'}]

def sql_select(data,columns):
    result=[]
    for row in data:
        selected_row= {col: row[col] for col in columns if col in row}
        result.append(selected_row)
    return result

selected_students=sql_select(students,["Name"])
for row in selected_students:
    print(row)

# Second table (departments)
departments = [
    {"dept_id": 101, "dept_name": "HR"},
    {"dept_id": 102, "dept_name": "IT"},
    {"dept_id": 103, "dept_name": "Finance"},
]

# Sample data structure (like a table)
employees = [
    {"id": 1, "name": "Alice", "dept_id": 101, "salary": 50000},
    {"id": 2, "name": "Bob", "dept_id": 102, "salary": 60000},
    {"id": 3, "name": "Charlie", "dept_id": 101, "salary": 55000},
]

# Function to simulate SQL INNER JOIN
def sql_inner_join(table1, table2, key1, key2):
    result = []
    for row1 in table1:
        for row2 in table2:
            if row1[key1] == row2[key2]:
                combined = {**row1, **row2}  # merge dictionaries
                result.append(combined)
    return result

# Example usage: SELECT * FROM employees INNER JOIN departments ON employees.dept_id = departments.dept_id
joined = sql_inner_join(employees, departments, "dept_id", "dept_id")
for row in joined:
    print(row)

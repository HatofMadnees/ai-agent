from functions.run_python_file import run_python_file

print('Testing: calculator/main.py (Usage)')
print(run_python_file("calculator", "main.py"))
print("-" * 30)


print('Testing: calculator/main.py "3 + 5"')
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("-" * 30)


print('Testing: calculator/tests.py')
print(run_python_file("calculator", "tests.py"))
print("-" * 30)


print('Testing: Security Breach (../main.py)')
print(run_python_file("calculator", "../main.py"))
print("-" * 30)


print('Testing: Non-existent file')
print(run_python_file("calculator", "nonexistent.py"))
print("-" * 30)

print('Testing: Wrong file type (lorem.txt)')
print(run_python_file("calculator", "lorem.txt"))



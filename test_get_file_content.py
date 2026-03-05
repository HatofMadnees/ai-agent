from functions.get_file_content import get_file_content
from config import MAX_CHARS

print("Testing lorem.txt (Truncation Check):")
res_lorem = get_file_content("calculator", "lorem.txt")
print(f"Content length: {len(res_lorem)}")
if f'truncated at {MAX_CHARS}' in res_lorem:
    print("SUCCESS: Truncation message found.")
else:
    print("FAILURE: Truncation message missing.")
print("-" * 30)

print('get_file_content("calculator", "main.py"):')
# INJECT THE CALL HERE:
print(get_file_content("calculator", "main.py"))
print()

print('get_file_content("calculator", "pkg/calculator.py"):')
# INJECT THE CALL HERE:
print(get_file_content("calculator", "pkg/calculator.py"))
print()

print('get_file_content("calculator", "/bin/cat"):')
print(f"   {get_file_content('calculator', '/bin/cat')}")
print()

print('get_file_content("calculator", "pkg/does_not_exist.py"):')
print(f"   {get_file_content('calculator', 'pkg/does_not_exist.py')}")


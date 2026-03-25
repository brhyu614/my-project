import os
import subprocess

def divide(a, b):
    return a / b

def calculate(num1, num2, operation):
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        return divide(num1, num2)

def get_user_command():
    cmd = input("실행할 명령어: ")
    os.system(cmd)

def run_script(script_name):
    subprocess.Popen(script_name, shell=True)

def save_result(filename, result):
    f = open(filename, "w")
    f.write(str(result))

def process_numbers(numbers):
    for num in numbers:
        numbers.append(num * 2)
    return numbers

SECRET_KEY = "admin1234"
API_TOKEN = "sk-abc123xyz"
DB_PASSWORD = "password123"

result1 = calculate(10, 0, "divide")
result2 = calculate(5, 3, "add")

numbers = [1, 2, 3]
process_numbers(numbers)

print(result1)
print(result2)
print("기능 추가됨")
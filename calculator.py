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
    import os
    cmd = input("실행할 명령어: ")
    os.system(cmd)

def save_result(filename, result):
    f = open(filename, "w")
    f.write(str(result))

SECRET_KEY = "admin1234"
API_TOKEN = "sk-abc123xyz"

result1 = calculate(10, 0, "divide")
result2 = calculate(5, 3, "add")

numbers = [1, 2, 3, 4, 5]
for num in numbers:
    numbers.append(num * 2)

print(result1)
print(result2)
print("기능 추가됨")
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age is too high!")
    return f"Valid age: {age}"

try:
    print(check_age(-5))
except ValueError as e:
    print(f"Error: {e}")
import sys
from collections import deque

buttons = [button[1:-1] for button in sys.stdin.read().strip().split(" ")]
print(buttons)

def get_reachable_values():
    visited = set()
    visited.add(0)

    q = deque()
    q.append(0)

    for _ in range(3):
        length = len(q)
        for _ in range(length):
            top = q.popleft()
            new_value = 0
            for button in buttons:
                if "*" in button:
                    new_value = multiply(top, button)
                elif "/" in button:
                    new_value = divide(top, button)
                elif ">" in button:
                    new_value = replace(top, button)
                elif button == "oct":
                    new_value = octal(top)
                elif button == "bksp":
                    new_value = remove_rightmost(top)
                else:
                    new_value = append(top, button)
                if new_value not in visited:
                    visited.add(new_value)
                    q.append(new_value)

    ans = 0
    for num in visited:
        ans += num
    return ans

def get_all_reachable_values():
    visited = set()
    visited.add(0)
    
    q = deque()
    q.append(0)
    
    while q:
        length = len(q)
        for _ in range(length):
            top = q.popleft()
            new_value = 0
            for button in buttons:
                if "*" in button:
                    new_value = multiply(top, button)
                elif "/" in button:
                    new_value = divide(top, button)
                elif ">" in button:
                    new_value = replace(top, button)
                elif button == "oct":
                    new_value = octal(top)
                elif button == "bksp":
                    new_value = remove_rightmost(top)
                else:
                    new_value = append(top, button)
                if len(str(new_value)) > 4:
                    continue
                if new_value not in visited:
                    visited.add(new_value)
                    q.append(new_value)
    
    ans = 0
    for num in visited:
        ans += num
    return ans

def append(value, button):
    to_append = int(button)
    if value == 0:
        return to_append
    return int(str(value) + button)
    
def multiply(value, button):
    factor = int(button[1:])
    return value * factor

def divide(value, button):
    divisor = int(button[1:])
    return value // divisor

def replace(value, button):
    prev, next = button.split("->")
    new_value = ""

    for digit in str(value):
        if digit == prev:
            new_value += next 
        else:
            new_value += digit

    return int(new_value)

def octal(value):
    new_value = ""

    while True:
        remainder = value % 8
        quotient = value // 8
        new_value = str(remainder) + new_value
        if quotient < 8:
            new_value = str(quotient) + new_value
            break
        value = quotient

    return int(new_value)

def remove_rightmost(value):
    return value // 10

ans1 = get_reachable_values()
print(ans1)

ans2 = get_all_reachable_values()
print(ans2)
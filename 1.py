import os

items = []

try:
    with open("1.txt", "r", encoding="utf-8") as file:
        for line in file:
            items.append(line.strip())
except FileNotFoundError:
    print(f"Error File not found")
except Exception as e:
    print(f"Other Issue {e}")


initial = 50

count = 0

for item in items:
    sign = item[0]
    number = item[1:]
    number = int(number)

    if sign =="L":
        initial-=number
        while initial < 0:
            initial+=100

        # if initial
    elif sign =="R":
        initial += number
        initial%=100

    if initial == 0:
        count+=1

print(initial)
print(count)


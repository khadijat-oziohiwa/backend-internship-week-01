numbers = [12, 45, 7, 89, 23]
highest = numbers[0]

for number in numbers:
    if number > highest:
        highest = number
print(f"Highest number: {highest}")
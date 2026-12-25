number = int(input("Enter a number: "))

print(f"====== MULTIPLICATION TABLE OF {number} ======")

for i in range(1, 13):
    print(f"{i} x {number} = {i * number}")
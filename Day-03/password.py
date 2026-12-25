password = "python123"
attempts = 3

while attempts > 0:
    guess = input("Enter password: ")
    if guess == password:
        print("Access granted")
        break
    else:
        attempts -= 1
        print(f"Wrong. {attempts} tries left")
if attempts == 0:
    print("Account locked")
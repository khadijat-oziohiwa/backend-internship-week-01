def get_grade(average):
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "F"


name = input("Enter your full name: ")
scores = []

while len(scores) < 5:
    try:
        score = float(input(f"Enter score for subject {len(scores) + 1}: "))
        if 0 <= score <= 100:
            scores.append(score)
        else:
            print("Score must be between 0 and 100 ")
    except ValueError:
        print("Please enter a number")


total = sum(scores)
average = total / len(scores)
grade = get_grade(average)

print("\n============ REPORT ==============")
print(f"Name: {name}")
print(f"Scores: {scores}")
print(f"Total: {total}")
print(f"Average: {average:.2f}")
print(f"Grade: {grade}")
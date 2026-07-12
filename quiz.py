print("===================================")
print(" Welcome to General Knowledge Quiz ")
print("===================================")

score = 0

# Question 1
answer = input("1. What is the capital of India? ")
answer = answer.strip().lower()

if answer == "delhi":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 2
answer = input("2. Who invented Python? ")
answer = answer.strip().lower()

if answer == "guido van rossum":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 3
answer = input("3. Which planet is called the Red Planet? ")
answer = answer.strip().lower()

if answer == "mars":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 4
answer = input("4. What is 5 + 7? ")
answer = answer.strip().lower()

if answer == "12":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 5
answer = input("5. Which language is famous for Data Science? ")
answer = answer.strip().lower()

if answer == "python":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("--------------------------------")
print(f"Quiz Completed!")
print(f"Your Score: {score}/5")
print("--------------------------------")
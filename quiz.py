# Quiz Program

print("Welcome to the Quiz Game!")
score = 0

# Question 1
print("\nQ1: What is the capital of Pakistan?")
print("a) Karachi")
print("b) Lahore")
print("c) Islamabad")
answer = input("Enter your answer (a/b/c): ")

if answer.lower() == "c":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is Islamabad.")

# Question 2
print("\nQ2: Which language is used for programming?")
print("a) Python")
print("b) English")
print("c) Math")
answer = input("Enter your answer (a/b/c): ")

if answer.lower() == "a":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is Python.")

# Question 3
print("\nQ3: 5 + 3 = ?")
print("a) 6")
print("b) 8")
print("c) 10")
answer = input("Enter your answer (a/b/c): ")

if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is 8.")

# Final Score
print("\nYour final score is:", score, "/ 3")

if score == 3:
    print("Excellent!")
elif score == 2:
    print("Good job!")
else:
    print("Try again!")



print("                Quiz Game By Darshan 😎")

print("")
score = 0

print("Q.1 Which planet is known as the Red Planet ?")
print("")
print("1. Venus")
print("2. Mars")
print("3. Jupiter")
print("4. Saturn") 
print("")

try:
    a = int(input("Enter Your Answer : "))
    if a < 1 or a > 4:
        print("Choose an answer only from options 1 to 4 ❌")
    elif a == 2:
        score = score + 1
        print("Correct ✅")
        print("")
        print(f"Your Current Score : {score}/5")
    else:
        print("Incorrect ❌")
except ValueError:
    print("Choose an answer only from options 1 to 4 ❌")

print("")

print("Q2. Which is the largest ocean on Earth ?")

print("")

print("1. Atlantic Ocean")
print("2. Indian Ocean")
print("3. Pacific Ocean")
print("4. Arctic Ocean")

print("")
try:
    b = int(input("Enter Your Answer : "))
    if b < 1 or b > 4:
        print("Choose an answer only from options 1 to 4 ❌")
    elif b == 3:
        print("Correct Again ✅")
        print("")
        score = score + 1
        print(f"Your Current Score : {score}/5")
    else:
        print("Incorrect ❌")
except ValueError:
    print("Choose an answer only from options 1 to 4 ❌")

print("")

print("Q3. Which country has the largest population in the world (current) ?")

print("")

print("1. China")
print("2. India") 
print("3. Brazil")
print("4. Russia")

print("")
try:
    c = int(input("Enter Your Answer : "))
    if c < 1 or c > 4:
        print("Choose an answer only from options 1 to 4 ❌")
    elif c == 2:
        print("Right ✅")
        print("")
        score = score + 1
        print(f"Your Current Score : {score}/5")
    else:
        print("Incorrect ❌")
except ValueError:
    print("Choose an answer only from options 1 to 4 ❌")

print("")

print("Q4. What is the chemical symbol for Gold ?")

print("")

print("1. Au") 
print("2. Ag") 
print("3. Go")
print("4. Gd")

print("")
try:
    d = int(input("Enter Your Answer : "))
    if d < 1 or d > 4:
        print("Choose an answer only from options 1 to 4 ❌")
    elif d == 1:
        print("True ✅")
        print("")
        score = score + 1
        print(f"Your Current Score : {score}/5")
    else:
        print("Incorrect ❌")
except ValueError:
    print("Choose an answer only from options 1 to 4 ❌")

print("")

print("Q5. Which is the longest river in the world ?")

print("")

print("1. Amazon River") 
print("2. Yangtze River") 
print("3. Nile River") 
print("4. Mississippi River")

print("")
try:
    e = int(input("Enter Your Answer : "))
    if e < 1 or e > 4:
        print("Choose an answer only from options 1 to 4 ❌")
    elif e == 3:
        print("Accurate ✅")
        score = score + 1
    else:
        print("Incorrect ❌")
except ValueError:
    print("Choose an answer only from options 1 to 4 ❌")

print("")

print((f"Your Final Score : {score}/5"))
print("")
if score == 5:
     print("Congratulations! You Got All Answers Correct 🥳")
elif score == 4:
     print("Good One 😄")
elif score == 3:
     print("Not Bad  👍🏻")
elif score == 2:
     print("It's Okay. Try Again 🙂")
elif score == 1:
     print("You Really Have To Work Hard 🤧")
else:
     print("Study Hard and Try Again 😭")
print("")
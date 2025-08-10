# Write a Python program that:
# Asks the user to input marks for 5 subjects.
# Calculates the average.
# Prints the grade based on the following:
# 80–100: A
# 70–79: B
# 60–69: C
# 50–59: D
# Below 50: Fail

num1 = int(input("Enter Mathematics marks"))
num2 = int(input("Enter English marks"))
num3 = int(input("Enter Kiswahili marks"))
num4 = int(input("Enter Science marks"))
num5 = int(input("Enter CRE marks"))
avg = (num1 + num2 + num3 + num4 + num5) / 5
print("Your average is", avg)
if avg<50:
    print("You have failed")
if avg>50 and avg<=59:
    print("Your grade is D")
if avg>59 and avg<=69:
    print("Your grade is C")
if avg>69 and avg<=79:
    print("Your grade is B")
if avg>79 and avg<=100:
    print("Your grade is A")

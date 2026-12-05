print("by Rizwan")
print("====================================")
print("Swimming Pool Entry Checker")
print("====================================")
age = int(input("Enter your age: "))
can_swim = input("Can you swim? (yes/no): ").strip().lower()
adult_here = input("Is there an adult present? (yes/no): ").strip().lower()
print("=====Swimming Pool Entry Checker=====")
if age <4:
    print("age toddler")
elif age <12:
    print("age child")
elif age <18:
    print("age teen")
else:
    print("age adult")
if can_swim == "yes" and adult_here == "yes":
    print("deep pool:access granted you can swim and adult is present")
    if age < 12 or can_swim == "no":
        print("shallow pool end stay in shallow pool end today")
if not adult_here == "yes":
    print("reminder: adult is not present, you cannot enter the pool")
if can_swim == "yes" and adult_here == "no":
    print("input error: please answer the question correctly, you cannot enter the pool")
input("Press enter to exit")
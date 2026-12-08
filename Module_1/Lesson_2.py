# Nested if-else statement

print("Choose a ride")
print("1. Bike")
print("2. Car")

Choice = int(input("Enter your choice (1 or 2): "))

if (Choice == 1):
    print("What type of bike did you choose?")
    print("1. Scooter")
    print("2. Scooty")
    Choice2=int(input("Enter your choice (1 or 2): "))  
    if Choice2 == 1:
        print("You chose Scooter.")
    else:  
        print("You chose Scooty.")
elif Choice == 2:
    print("What type of car did you choose?")
    print("1. Sedan")
    print("2. SUV")
    Choice3=int(input("Enter your choice (1 or 2): "))    
    if Choice3 == 1:
        print("You chose Sedan.")
    else:
        print("You chose SUV.")
else:
    print("Invalid choice. Please select either 1 or 2.")
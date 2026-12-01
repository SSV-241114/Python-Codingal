mc = input("Did you have a medical cause? (Y/N): ").strip().upper()
if mc == "Y":
    print("You are allowed.")
else:
    atten = int(input("Enter the attendance of the students:"))
    if atten >= 75:
        print("Allowed.")
    else:
        print("Not allowed.")
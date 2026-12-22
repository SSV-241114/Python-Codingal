str_1 = input("Enter a string to get the times table: ")
print(str_1, "is your string")
for i in range(1, 11):
    table = int(str_1) * i
    print(table)

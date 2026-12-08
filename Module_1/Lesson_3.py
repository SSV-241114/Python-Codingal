n = int(input("Enter a number whoses sum you want to find: "))
sum = 0
for i in range(1, n + 1):
    sum += i
print("/nSum=", sum)




string = input("Enter a string: ")

string2 = ('')
for i in string:
    string2 = i + string2
print("\nThe original string is: ", string)
print("The reversed string is: ", string2)

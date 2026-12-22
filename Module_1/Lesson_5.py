# Sum of natural numbers
n = int(input("Enter the value of terms: "))
sum = 0
i = 1
while i <= n:
    sum = sum + i
    i = i + 1
print("\nSum=", sum)

# Infinity
i=0
while i<=10:
    print("I will run for ever", i)
    i = i + 1

# Arm strong number
num = int(input("Enter a number: "))
temp = num
sum = 0
while temp > 0:
    digit = temp % 10
    print(digit)
    sum += digit ** 3
    print(sum)
    temp //= 10
    print(temp)
if num == sum: 
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
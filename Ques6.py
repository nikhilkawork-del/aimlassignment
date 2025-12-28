# Question 6 - Write a Python program to calculate the standard deviation of a given list of numerical values 
# without using any built-in statistical or numerical libraries.

def stddev(numbers):
    if len(numbers) == 0:
        print("Standard Deviation: Undefined (empty list)")
    else:
        n = len(numbers)
        total = 0
        for num in numbers:
            total += num
        mean = total / n
        sqrsum = 0
        for num in numbers:
            sqrsum += (num - mean) ** 2
        variance = sqrsum / n
        std_dev = variance ** 0.5
        print(f"Standard Deviation:{std_dev}")

try:
    n = int(input("Enter number of elements:"))
    l = []
    for i in range(n):
        x = float(input(f"Enter Element: "))
        l.append(x)
    stddev(l)
except:
    print("Error")
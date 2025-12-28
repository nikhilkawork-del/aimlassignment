# Question 5 -Write a Python program to calculate the mean, median, and mode of a given list of numerical values.
# The program should compute each statistical measure manually, without using any built-in statistical functions or external libraries.
# Requirements: 1. Accept a list of integers or floating-point numbers.
# 2. Sort the list to calculate the median.
# 3. Count occurrences of each value to determine the mode.
try:
    n = int(input("Enter number of elemnts: "))
    if n == 0 :
        print("Mean: Undefined (empty list)")
        print("Median: Undefined (empty list)")
        print("Mode: Undefined (empty list)")
    else:
        total = 0
        l = []
        #taking input
        for i in range(n):
            x = float(input(f"Enter Element: "))
            total += x
            l.append(x)
        #sorting
        for j in range(n):
            for k in range(n-1):
                if l[k] > l[k+1]:
                    temp = l[k]
                    l[k] = l[k+1]
                    l[k+1] = temp
        #median
        if n%2==1:
            print(f"Median is {l[int((n-1)/2)]}")
        else:
            print(f"Median is { (l[int(n/2)] + l[int(n/2 -1)])/2 }")
        #mode
        feq = {}
        maxm = 0
        for num in l:
            if num in feq:
                feq[num] += 1
            else:
                feq[num] = 1
        for i in feq:
            if feq[i] > maxm:
                maxm = feq[i]
        modes = []
        for key in feq:
            if feq[key] == maxm:
                modes.append(key)
        if len(modes) == 1:
            print(f"Mode = {modes[0]}")
        else:
            print(f"Multiple Modes = {modes}")
except:
    print("Error")
# Question 3- Write a Python program to generate and display the Fibonacci series up to a given number of terms.
# Hint: The Fibonacci series is a sequence of numbers where:
# •
# The first two terms are 0 and 1
# •
# Each subsequent term is the sum of the previous two terms

try:
  n = int(input("Enter number of terms: "))
  a = 0
  b = 1
  print(a)
  print(b)
  for i in range(n):
    x = a + b
    print(x)
    a = b
    b = x
except:
  print("error occured")
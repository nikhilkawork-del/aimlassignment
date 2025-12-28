# Question 4- Write a Python program to print numbers from 1 to N following the rules below:
# •
# Print “Fizz” if the number is divisible by 3
# •
# Print “Buzz” if the number is divisible by 5
# •
# Print “FizzBuzz” if the number is divisible by both 3 and 5
# •
# Otherwise, print the number itself

try:
  n = int(input("Input number: "))
  for i in range(1,n+1):
    if i%5 == 0 and i%3 == 0:
      print(f"{i}:FizzBuzz")
    elif i%3==0:
      print(f"{i}:Fizz")
    elif i%5==0:
      print(f"{i}:Buzz")
except:
  print("Eror Occured")

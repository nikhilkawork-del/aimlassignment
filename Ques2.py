# Question 2-Write a Python program that calculates the average (mean) of a given list of 
# numerical values without using the built-in sum() function or any other library function 
# that directly computes the total.

list1 = [1,2,3,4,5]
len = 0
mean = 0
for i in list1:
  mean = mean + i
  len = len +  1
print(mean/len)
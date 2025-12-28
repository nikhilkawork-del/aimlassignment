# Question 7 - Write a Python program to perform matrix addition for two matrices of the same dimensions using pure 
# Python, without using any external libraries such as NumPy.
# Defination:
# 𝑨=[𝒂𝒊𝒋]and𝑩=[𝒃𝒊𝒋]
# Then the sum matrix 𝑪=𝑨+𝑩is defined as:
# 𝒄𝒊𝒋=𝒂𝒊𝒋+𝒃𝒊𝒋
# Program Requirements
# 1.
# Accept two matrices as input in the form of nested lists.
# 2.
# Ensure both matrices have the same number of rows and columns.
# 3.
# Add corresponding elements of the matrices.
# 4.
# Store the result in a new matrix.
# 5.
# Display the resulting matrix in proper matrix format.
# 6.
# Handle invalid cases where matrix dimensions do not match

def inputmatrix():
    r = int(input("Enter number of rows: "))
    c = int(input("Enter number of columns: "))
    m = []
    for i in range(r):
        row  = []
        for j in range(c):
            x = int(input(f"Enter A{i}{j} element: "))
            row.append(x)
        m.append(row)
    return m

def summatrix(m1,m2):
    m = []
    r1 = len(m1)
    c1 = len(m1[0])
    r2 = len(m2)
    c2 = len(m2[0])
    if r1 == r2 and c1 == c2:
        for i in range(r1):
            row = []
            for j in range(c1):
                row.append(m1[i][j] + m2[i][j])
            m.append(row)
    else:
        print("ROWS AND COLUMNS ARE NOT EQUAL!")
    return m

def show(m):
    r = len(m)
    c = len(m[0])
    for i in range(r):
        for j in range(c):
            print(m[i][j],end=" ")
        print("\n")

try:
    m1 = inputmatrix()
    m2 = inputmatrix()
    m  = summatrix(m1,m2)
    show(m)
except:
    print("Error")


# Question 9-Write a Python program to calculate the determinant of a square matrix.
# Program Requirements
# 1.
# Accept a square matrix (2×2 or 3×3).
# 2.
# Validate that the matrix is square.
# 3.
# Use the determinant formula:
# 4.
# Display the determinant value.
# 5.
# Print an error message for non-square matrices.


def inputmatrix(n):
    m = []
    for i in range(n):
        row  = []
        for j in range(n):
            x = int(input(f"Enter A{i}{j} element: "))
            row.append(x)
        m.append(row)
    return m

def two(m):
    det = (m[0][0]*m[1][1] - m[0][1]*m[1][0])
    print(f"Detrminant is:{det}")

def three(m):
    a = m[0][0]
    b = m[0][1]
    c = m[0][2]
    d = m[1][0]
    e = m[1][1]
    f = m[1][2]
    g = m[2][0]
    h = m[2][1]
    i = m[2][2]

    det= (a*(e*i - f*h)- b*(d*i - f*g)+ c*(d*h - e*g))
    print(f"Detrminant is:{det}")

try:
    n = int(input("Enter number of rows: "))
    c = int(input("Enter number of column: "))
    if n == c:
        m = inputmatrix(n)
        if n==2:
            two(m)
        elif n==3:
            three(m)
        else:
            print("Only 2x2 and 3x3 are accepted")
    else:
        print("Number of Rows and Columns should be same")
except:
    print("Error")
# Question 8- Write a Python program to calculate Mean Absolute Error (MAE) and Mean Squared Error (MSE) between actual values and predicted values without using any built-in statistical libraries.
# Definitions: 𝑴𝑨𝑬=𝟏𝒏Σ∣𝒏𝒊=𝟏𝒚𝒊−𝒚̂𝒊∣ 𝑴𝑺𝑬=𝟏𝒏Σ(𝒏𝒊=𝟏𝒚𝒊−𝒚̂𝒊)𝟐
# Where:
# •
# 𝒚𝒊= actual value
# •
# 𝒚̂𝒊= predicted value
# •
# 𝒏= number of observations
# Program Requirements
# 1.
# Accept two lists:
# o
# One containing actual values
# o
# One containing predicted values
# 2.
# Ensure both lists are of equal length.
# 3.
# Calculate Both MSE and MAE

try:
    actual = []
    predicted = []

    n = int(input("Enter number of elemnts of actual : "))
    for i in range(n):
        x = float(input(f"Enter Element: "))
        actual.append(x)
    n = int(input("Enter number of elemnts of predicted : "))
    for i in range(n):
        x = float(input(f"Enter Element: "))
        predicted.append(x)

    if len(actual) == 0 or len(predicted) == 0:
        print("Lists must not be empty")

    elif len(actual) != len(predicted):
        print("Actual and Predicted lists must have the same length")

    else:
        abs_error_sum = 0
        n = len(actual)
        for i in range(n):
            abs_error_sum += abs(actual[i] - predicted[i])
        mae = abs_error_sum / n
        squared_error_sum = 0
        for i in range(n):
            squared_error_sum += (actual[i] - predicted[i]) ** 2
        mse = squared_error_sum / n
        print("Mean Absolute Error (MAE):", mae)
        print("Mean Squared Error (MSE):", mse)
except:
    print("Error")
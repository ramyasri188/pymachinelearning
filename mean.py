# Read numbers from the user
numbers = list(map(float, input("Enter numbers separated by space: ").split()))

# Calculate mean
mean = sum(numbers) / len(numbers)

# Display result
print("Mean is:", mean)

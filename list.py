# Create a new list containing numbers 1 through 5
numbers = [1, 2, 3, 4, 5]
print("Original list:", numbers)

# Append the number 6 to the end of the list
numbers.append(6)
print("After appending 6:", numbers)

# Insert the number 0 at the beginning of the list
numbers.insert(0, 0)
print("After inserting 0 at the beginning:", numbers)

# Remove the first occurrence of the number 2
numbers.remove(2)
print("After removing 2:", numbers)

# Sort the list in ascending order
numbers.sort()
print("Sorted list:", numbers)

# Print the third element of the list
print("Third element:", numbers[2])

# Create a copy of the list using slicing
copied_list = numbers[:]
print("Copied list:", copied_list)
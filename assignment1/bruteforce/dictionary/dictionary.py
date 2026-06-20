text = """apple banana pinapple
strawberry banana apple"""

from collections import Counter

words = text.split()
frequency = Counter(words)

print(frequency)
 










 # Create a dictionary with employee details
employee = {
    "id": 101,
    "name": "Swetha",
    "salary": 50000
}

# Add branch and phone number
employee["branch"] = "IT"
employee["phone"] = "9876543210"

# Display all keys and values using a loop
print("Employee Details:")
for key, value in employee.items():
    print(key, ":", value)

# Make a copy before deleting
employee_copy = employee.copy()

# Print dictionary before deleting
print("\nDictionary before deleting:")
print(employee_copy)

# Pop the last added key-value pair
removed_pair = employee.popitem()

# Print removed pair
print("\nRemoved Pair:")
print(removed_pair)

# Print dictionary after deleting
print("\nDictionary after deleting:")
print(employee)





num = [1,1,1,2,2,3]
k = 2
freq = {}
for i in num:
    if  i in freq:

    else:
        freq[i = 1]
        #sort by the frequency



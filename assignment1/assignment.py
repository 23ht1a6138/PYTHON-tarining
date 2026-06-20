# Read number of test cases
T = int(input())

# Process each test case
for _ in range(T):
    S = input()
    
    # Count vowels (both uppercase and lowercase)
    vowels = "aeiouAEIOU"
    count = 0
    
    for char in S:
        if char in vowels:
            count += 1
    
    # Print the vowel count
    print(count)
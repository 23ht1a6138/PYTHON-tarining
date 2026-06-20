#find the longest substring
# without repesting any character
# example:
# input:"abcabcbb"
# output:3   -->abc
def longest_substring_length(s):
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)

    return max_length

# Example
s = "abcabcbb"
print(longest_substring_length(s))
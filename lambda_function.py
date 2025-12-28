# A lambda function is a small, anonymous function in Python
# (a function without a name) used for short, one-line operations.

# No def
# No function name
# Only one expression
# Returns value automatically


# EXAMPLE1-: find the sum of two number 
add = lambda a, b: a + b
print(add(2, 3))

# EXAMPLE2-: find the square 
square = lambda x: x * x
print(square(5))

# EXAMPLE3-: find the length of word
word = "apple"
length = lambda x: len(x)
print(length(word))

# EXAMPLE4-: check the number even and odd
nums = [1, 2, 3, 4, 5, 6]
even = list(filter(lambda x: x % 2 == 0, nums))
print(even)

# EXAMPLE5-: find the square of multiple number
nums = [1, 2, 3, 4]
squares = list(map(lambda x: x * x, nums))
print(squares)

# EXAMPLE6-:
data = [(1, 3), (4, 1), (2, 2)]
sorted_data = sorted(data, key=lambda x: x[1])
print(sorted_data)

# QUESTION1-:Use lambda to check if a number is positive or negative.
# number=2
check= lambda x: "Positive" if x < 0 else "Negative" 
print(check(6))



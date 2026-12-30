# String
# Strings in python are surrounded by either single quotation marks, or double quotation marks.
x = "Hello World"
y = 'Hello World'

# assign strings to variables

x = "Python is awesome"
print(x)

# multiline_string
x = """Python is a high-
level, interpreted, interactive and object-oriented"""
print(x)

# slicing strings
H = "Hello, World!"
print(H[1:5]) # returns the characters from position 1 to 4 (5 not included)

#  Slice From the Start

x = "Hello, World!"
print(x[:5]) # returns the characters from the start to position 5 (not included)

# Slice To the End
x = "Hello, World!"
print(x[2:]) # returns the characters from position 2 to the end

# Python - Modify Strings

x = "Hello, World!"
print(x.upper()) # returns the string in upper case

print(x.lower()) # returns the string in lower case

print(x.strip()) # returns the string without any whitespace at the beginning or the end

print(x.replace("H", "J")) # replaces a string with another string

print(x.split(",")) # splits the string into substrings if it finds instances of the separator

# String Concatenation

x = "Hello"
y = "World"
z = x + y
print(z) # returns HelloWorld

# Format - Strings
age = 36
txt = f"My name is John, I am {age}"
print(txt)

# Distinct Characters in Python Strings

text = "programming"
distinct_chars = set(text)
print(distinct_chars) 
print(len(distinct_chars)) # returns 8

# without set
text = "programming"
distinct_chars = []
for char in text:
    if char not in distinct_chars:
        distinct_chars.append(char)
print(distinct_chars)
print(len(distinct_chars))














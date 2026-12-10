# A literal is a fixed value written directly in source code.

a = 0b1010  # Binary literal
b = 100  # Decimal literal
c = 0o310  # Octal literal
d = 0x12c  # Hexadecimal literal

# Floating-point literals:
float_1 = 10.5
float_2 = 10.5e2
float_3 = 10.5e-3

# Complex literal:
x = 3.14j
print(x.real)  # Display the real component.
print(x.imag)  # Display the imaginary component.

# String literals:
string = 'This is Python'
strings = "This is Python"
char = "C"  # Python represents single characters as strings.
multiline_str = """This is a multiline string with more than one line code."""
unicode = u"\U0001f600\U0001F606\U0001F923"  # Unicode escape sequences.
raw = r"raw \n string"

print(string)
print(strings)
print(unicode)
print(raw)


# Boolean literals behave like integers in arithmetic: True is 1 and False is 0.
a = True + 4
b = False + 5

print("a: ", a)
print("b:", b)

# None represents the absence of a value.
a = None
print("None")
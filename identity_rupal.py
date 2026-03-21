#integer example
num = 25
print("Integer Before:", id(num))
num += 10
print("Integer After:", id(num))

# Float example
price = 99.9
print("\nFloat Before:", id(price))
price *= 2
print("Float After:", id(price))

# String example
text = "Python"
print("\nString Before:", id(text))
text = text.upper()
print("String After:", id(text))

# List example
numbers = [5, 10, 15]
print("\nList Before:", id(numbers))
numbers.extend([20])
print("List After:", id(numbers))

# Tuple example
coords = (4, 5)
print("\nTuple Before:", id(coords))
coords = coords + (6,)
print("Tuple After:", id(coords))

print("\nNEW CHANGE")
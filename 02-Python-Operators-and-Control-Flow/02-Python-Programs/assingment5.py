num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))

result = num1 & num2

print(f"\nFirst number : {num1} (binary: {bin(num1)})")
print(f"Second number: {num2} (binary: {bin(num2)})")
print(f"Bitwise AND  : {result} (binary: {bin(result)})")

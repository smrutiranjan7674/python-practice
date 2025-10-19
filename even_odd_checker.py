# number is a variable that accepts the user input
number = int(input("Enter a number: "))
# here if the number modulus 2 gives a remainder 0 then the number is even else odd
if number % 2 == 0:
    print(f"The number {number} is even.")
else:
    print(f"The number {number} is odd.")
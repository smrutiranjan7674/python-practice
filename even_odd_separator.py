#Write a program that asks the user to enter 10 integers. Then: Separate them into even and odd numbers. Print both lists of numbers.
even_numbers_list = [ ] #stores the even numbers
odd_numbers_list = [ ] #stores the odd numbers
#the for loop iterates 10 times and accepts 10 user inputs
for i in range(10):
    #input function to accept user input
    num = int(input("Enter a number: "))
    #if condition to check if the input number is even or odd
    if num % 2 == 0:
        even_numbers_list.append(num) #if the number is even, the variable even_numbers_list is appended with it
    else:
        odd_numbers_list.append(num) #if the number is odd, the variable odd_numbers_list is appended with it
print(f"Even numbers: {even_numbers_list}") #print the even numbers stored in even_numbers_list
print(f"Odd numbers: {odd_numbers_list}") #print the odd numbers stored in even_numbers_list
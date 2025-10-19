#Write a program that asks the user for 5 numbers and then prints: The sum of those numbers, The average of those numbers
numbers_list = [ ] #create a list
for i in range(5): #the loop iterates for 5 times
    num = int(input("Enter a number: ")) #asks the user for input the number of time mentioned in for loop
    numbers_list.append(num) #the append() function appends the user input to the list numbers_list
numbers_tuple = tuple(numbers_list) #converts the list to tuple as it cant be appended later
total = sum(numbers_tuple) #the sum() function calculates the sum of the values in numbers_tuple
average = total/len(numbers_tuple) #the len() function calculates the length of values in numbers_tuple
print(f"Sum is {total}") #prints the total
print(f"Average is {average}") #prints the average
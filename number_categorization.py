#accepts user input
numbers_input = input("Enter numbers separated by commas: ")
#this block handles if a user inputs anything else except integers
try:
    #converts comma separated list of integers
    numbers_list = [int(i) for i in numbers_input.split(',')]
except ValueError:
    print("⚠️ Please enter only integers")
    exit()

#stores positive numbers
positive_numbers = [ ]
#stores negative numbers
negative_numbers = [ ]
#stores zeros
zeros = [ ]
#the function categorizes the integers into positive, negative or zeros
def categorize_numbers(numbers_list):
    #for loop to iterate through the user input
    for num in numbers_list:
        #if the number is positive, then the value is stored in the positive_numbers variable
        if num > 0:
            positive_numbers.append(num)
        #if the number is negative, then the value is stored in the negative_numbers variable
        elif num < 0:
            negative_numbers.append(num)
        #else the number is stored in the zero variable
        else:
            zeros.append(num)
    #prints numbers stored in positive_numbers
    print(f"Positive numbers: {positive_numbers}")
    print(f"Negative numbers: {negative_numbers}")
    print(f"Zero: {zeros}")
    #the len() counts the number of elements in the varioables and prints them
    print(f"positive: {len(positive_numbers)}, negative: {len(negative_numbers)}, zeros: {len(zeros)} ")
#function is called here
categorize_numbers(numbers_list)

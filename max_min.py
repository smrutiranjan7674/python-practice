#the parameterized function accepts a number list and caluclates its maximum, minimum & average
def analyze_numbers(numbers_list):
    #stores the maximum value and uses built in max()
    max_number_in_list= max(numbers_list)
    #stores the minimum value and uses built in min()
    min_number_in_list= min(numbers_list)
    #stores the average value and uses built in sum() & len()
    avg_number_of_list= sum(numbers_list)/len(numbers_list)

    print(f"Number list is {numbers_list}" )
    print(f"Maximum number is {max_number_in_list}" )
    print(f"Minimum number is {min_number_in_list}" )
    print(f"Average number is {avg_number_of_list}" )
#accepts the user input as the numbers list
numbers_input = input("Enter list of numbers separated by commas: ")
#converts the input to integer a and stores in list []
#numbers_list = [int(i) for i in numbers_input.split(',')]
#implemented error handling
try:
    numbers_list = [int(i) for i in numbers_input.split(',')]
except ValueError:
    print("⚠️ Please enter only numbers separated by commas.")
    exit()
#function is called here
analyze_numbers(numbers_list)
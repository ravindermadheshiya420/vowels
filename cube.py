#cube the number using python 

numbers = [1,2,3,4,5,6,7,8,9,22,44,13,26,67,88,909,35,]
def cube_numbers(num_list):
    return[n**3 for n in num_list]
cube_list = cube_numbers(numbers)
print("orignal numbers : " , numbers)
print("cube of all numbers  : ", cube_list)

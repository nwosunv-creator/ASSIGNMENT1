count =1 
numbers =[]
while count<=5:
    my_input = int(input(f"enter the value{count}:"))
    numbers.append(my_input)
    count+1
    
    # the total
    total = sum(['num for in numbers'])
    #the count of numbers
    count_numbers = len(numbers)
    #the mean
    mean= total/count_numbers
    print("the mean of the five numbers is "+ str(mean))
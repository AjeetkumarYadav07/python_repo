# Print only even numbers.

# nums = [1 ,2, 3, 4, 5, 6, 7, 8, 9]

# for i in range(nums):
#     if nums % 2 : 0 
#     return nums



# sum Numbers 

def sum_numbers(a , b):
    return a+b 

print(sum_numbers(44, 34))

#create dictionaries and print

users = {
    "name": "Rahul",
    "age" : 25 ,
    "city": "Pune"
}

print(users["name"] , "lives in " , users["city"] )

# Using list comprehension, create a new list:

nums = [1 , 2, 3 , 4]
print(nums)
newList = [n*n for n in nums]
print(newList)
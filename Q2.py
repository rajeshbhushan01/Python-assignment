"""Write a Python program to accept a list of integers and perform the following:
• Remove duplicates
• Sort in ascending and descending order
• Display the second largest and smallest element """


nums = list(map(int, input("Enter integers separated by spaces: ").split()))

#  Remove duplicates using set(), then convert back to list
unique_nums = list(set(nums))
print("\nList after removing duplicates:", unique_nums)

#  Sort the list in ascending order
unique_nums.sort()
print("List in ascending order:", unique_nums)

#  Sort the list in descending order
descending_nums = sorted(unique_nums, reverse=True)
print("List in descending order:", descending_nums)

#  Display the second smallest and second largest elements
if len(unique_nums) >= 2:
    print("Second smallest element:", unique_nums[1])
    print("Second largest element:", unique_nums[-2])
else:
    print("Not enough elements to find second smallest/largest.")

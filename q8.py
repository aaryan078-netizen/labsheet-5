my_tuple = ("hello","python","apple","mango")
item = input("Enter an item to find index: ")
if item in my_tuple:
    index = my_tuple.index(item)
    print(item, "is found at index:", index)
else:
    print(item, "is not found in the tuple.")
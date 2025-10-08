my_tuple = ("Apple", "Banana", "Cherry", "Mango", "Orange")
item = input("Enter an item to search: ").capitalize()
if item in my_tuple:
    print(item, "exists in the tuple.")
else:
    print(item, "does not exist in the tuple.")
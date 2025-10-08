my_tuple = ("Apple", "Banana", "Cherry", "Apple", "Mango", "Apple", "Orange")
item = input("Enter an item to count: ").capitalize()
count = my_tuple.count(item)
print(item, "occurs", count, "time in the tuple.")
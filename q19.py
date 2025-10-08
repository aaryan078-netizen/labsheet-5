tuple1=(33,45,53,23,33)
new_list=[]
for item in tuple1:
    if item not in new_list:
        new_list.append(item)
new_tuple=tuple(new_list)
print("My Tuple:",tuple1)
print("Tuple without duplicates:",new_tuple)
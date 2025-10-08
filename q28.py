tuple=(3,4,2,7,3,2)
elements=()
repeated=()
for item in tuple:
    if item in elements:
        if item not in repeated:
            repeated+=(item,)
    else:
        elements += (item,)
print("mix tuple:",tuple)
print("repeated element in tuple:",repeated)
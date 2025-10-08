nested_tuple = (1, (2, 3), 4, (5, 6))

flat_tuple = ()
for item in nested_tuple:
    if isinstance(item, tuple):
        flat_tuple += item
    else:
        flat_tuple += (item,)

print("Flattened Tuple:", flat_tuple)

tuple1 = (1, 2, 3, 4, 5)
tuple2 = (4, 5, 6, 7, 8)
diff = tuple(set(tuple1) - set(tuple2))

print("Tuple1:", tuple1)
print("Tuple2:", tuple2)
print("Difference (Tuple1 - Tuple2):", diff)

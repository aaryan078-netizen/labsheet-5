tuple=(43,76,"hy",34,22)
sum=0
for item in tuple:
    if type(item)==int:
        sum+=item

print("tuple:",tuple)
print("Sum of numeric value",sum)
        
my_ds = [23, "Jane", 560, ["Lesson", "Maths", {"currency": "KES"}], 987, (76, "John")]

print(my_ds[3][2]["currency"])

print(my_ds[2])

print(my_ds[3][1])

my_ds[3][2]["amount"]= 90
print(my_ds)

temp=list(my_ds[5])
temp[1]="Jane"
my_ds[5]=tuple(temp)
print(my_ds)
                                                                           
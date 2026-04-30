numbers= (10,20,30,40,50)

numberslist=list(numbers)
numberslist.append(60)
print(numberslist)
index=numberslist.index(30)
numberslist[index]= 35
numbers=tuple(numberslist)
print(numbers)

values=(15,5,30,25,10)
valueslist=list(values)
valueslist.sort()
values=tuple(valueslist)
print(values)

fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
banana=fruits.count('banana')
print(banana)
fruitslist=list(fruits)
while 'banana' in fruitslist:
    fruitslist.remove('banana')
fruits=tuple(fruitslist)
print(fruits)

names = ("Alice", "Bob", "Charlie", "David") 
nameslist=list(names)
nameslist.sort(reverse=True)
names=tuple(nameslist)
print(names)

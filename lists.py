fruits=['Apple','Grapes','Avocados','Watermelon','Banana']
print(fruits)
print(type(fruits))
#index
print(fruits[4])
#slicing
print(fruits[1:4])
#update
fruits[1]='Lemons'
print(fruits)
fruits[0]='Passionfruits'
print(fruits)

fruits.sort()
print(fruits)

fruits.pop(3)
print(fruits)

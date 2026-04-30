my_dict={
    'name':'Mwania Hope',
    'age': 18,
    'gender':'female',
    'city':'Kiambu'
}
print(my_dict)
print(type(my_dict))

print(my_dict['age'])
print(my_dict['gender'])

#update
my_dict['age']= 28
print(my_dict)

# add
my_dict['occupation'] = 'Software Developer'
print(my_dict)

#methods
#pop(removes the specified key)
my_dict.pop('age')
print(my_dict)

#popitem(removes the last item)
my_dict.popitem()
print(my_dict)
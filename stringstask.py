text="JOHn  . "
text=text.replace('.','')
text=text.strip()
text=text.lower()
print(text)

text="The Dog Breed is German Shepherd"
text2=text[8:24]
print(text2)

text="Defeats for the Clinton forces, this was her moment of triumph"
text3=text[16:30]
print(text3)

text="The lazy dog; ran so fast; it hit the wall"
text4=text.split(";")
print(text4)
print(len(text4))

first_name= "Joh.n"
last_name= "Do,e"
first_name= first_name.strip()
text5=first_name.replace(".", "")
text6=last_name.replace(",", "")
fullname=text5+" "+text6
print(fullname)

r='["E","W","C"]'
r=r.replace(',','')
r=r.replace('"', '')
r=r.replace('[','')
r=r.replace(']','')
print(r)
def name():
    print("My name is Memoona")
name()
def intro(name,age,city):
    return f"my name is {name} and my age is {age} and my city is {city} "
print(intro("memoona",22,"mirpur"))
square=lambda x: x**2
print(square(4))
numbers=[1,2,3,4,5,6,7,8,9,10]
ten=list(map(lambda x:x*10,numbers))  #map funciton
print(ten)
odd=list(filter(lambda x:x%2!=0,numbers)) #filter function
print(odd)
file=open("C:/Users/Memoona Waheed/Desktop/document.txt","w")
file.write("my name is memoona")
file.close()
# try:
#     input=int(input("enter your age"))
#     print(input)
# except ValueError:
#     print("invalid age")
def numbers(*counts,**number):
    print(counts)
    print(number)
numbers(1,2,3,4,5,one=1,two=2,three=3,four=4)

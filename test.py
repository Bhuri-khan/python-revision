
#all methods and data types basic practice 

a=15
b=15.5
print(type(a))
print(type(b))
print(a+b)

name="bhuri"
age=20
print(type(name))
print(type(age))
print(f"{name},{age}")
list=["apple","mango","banana","orange"]
print(type(list))
print(list)
print(list[0])
numbers=(10, 20, 30, 40, 50)
print(type(numbers))
print(numbers)
print(numbers[4])
student={
    "name":"bhuri",
    "age":"20",
    "class":"python"
}
print(type(student))
print(student)
print(student["name"])
numbers={ 10, 20, 30, 20, 40, 10}
print(type(numbers))
print(numbers)
numbers.add(50)
# print(numbers)
a=20
b=10
c=a>b
d=a==b
print(c)
print(d)
print(type(c))
print(type(d))
a="100"
b=50
a=int(a)


print(int(a)+b)
print(type(a))
print(type(b))
price="99.50"
b=10.5

a=float(price)
print(a)
print(type(a))
print(a+b)

a="50"
b="25"
a=int(a)
b=int(b)
print(int(a+b))
print(type(a))
print(type(b))
print((a*b))
print(a-b)
print(a/b)
marks = [80, 90, 75, 85, 95]
len(marks)
print(marks)
print(type(marks))
print(len(marks))
print(sum(marks))
print(sum(marks) / len(marks))
print(max(marks))
student={
    "name":"bhuri",
    "marks":"80",
    "class":"python"
}
print(type(student))
print(student["name"])
student["marks"] = 95
print(student)

set={"red", "blue", "green"}
print(set)
print(type(set))
set.add("yellow")
print(set)
set.remove("blue")
print(set)
numbers = (10, 20, 30, 40, 50)
print(numbers)
print(type(numbers))
print(len(numbers))
print(sum(numbers))
print(numbers[4])
name = "Bhuri"

age = 20 

height = 5.4 

is_student = True 
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))
print(f"{name},{age},{height},{is_student}")

a=10
b=10.5
print(type(a))
print(type(b))
print(a+b)
name="bhuri"
age="20"
print(type(name))
print(type(age))
print(f"{name},{age}")

a=20
b="20"
print(type(a))
print(type(b))
print(int(b)+a)

a="50"
b=20
a=int(a)
print(type(a))
print(type(b))
print("sum",a+b)



# set method and practice set 
# add methods set main element add karta hai
set={1,2,3,4,5}
set.add(6)
print(set)
# update values ko add bhi karta hai update bhi karta hai
set={1,2,3,4,5,6}
set.update([8,7,9])
print(set)
#  remove methods set se element ko remove karta hai
s={10,20,30,40}
s.remove(20)
s.discard(50)
print(s)
# discard element main nhi hota hai to bhi error nhi deta hai
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))

list=[1,2,3,4,5]
list.reverse()
print(list)
set={1,2,3,4,5,6}
print("type is ",type(set))
print(len(set))
print(sum(set))
print(min(set))
print(max(set))

tuple = (10, 20, 30, 40)
print(type(tuple))
print(tuple.count(20))
print(tuple.index(30))
print(len(tuple))       
print(max(tuple))       
print(min(tuple))       
print(sum(tuple))       
print(20 in tuple)      
print(tuple[0])         
print(tuple[1:3])       
print(tuple[::-1])
print(tuple + (60,))

a = 10
b = 3.5
c = "20"

print(type(a + b))
print(type(str(a)))
print(type(int(c)))
print(type(a / 2))
print(type(a // 3))
















set={
    "name":"bhuri",
    "age":20,
    "subject":"python"   
}
import random

list=[]
for i in range(100):
    list.append(random.randint(1, 100))
    list.sort()
print(list)
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}

for key, value in student.items():
    print(key, value)
    
# ye keys key ko bata hai    
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}    
    
    
print(student.keys())
# ye values hi values batata hai
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}
print(student.values())
# ye dictionary main jitne items hote hain unhe puri dictionry print karate hain
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}
print(student.items())
# new data ko add kardeta hai
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}
student.update({"name":"yesna"})
print(student)
# only get ka use key hoti hai
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}
print(student.get("name"))
print(student)
# only key leta hai pop
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}

print(student.pop("name"))
# ye hamari dictionary ko copy katdeta hai
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}
print(student.copy())
# ye dictionary se data ko remove katdeta hai
student = {
    "name": "Bhuri",
    "age": 20,
    "course": "Python"
}
student.clear()
print(student)



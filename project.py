import json
def add_students():
    with open("project.json","r") as file:
        data=json.load(file)

    n = int(input("kitne student add karne hai? "))

    for i in range(n):
        print(f"\nEnter Student {i+1} Details")
        

        name = input("Enter Student Name: ")
        student_id = input("Enter Student ID: ")
        hindi_marks = float(input("Enter Subject Hindi Marks: "))
        english_marks= float(input("Enter Subject English Marks: "))
        math_marks = float(input("Enter Subject Math Marks: "))
        total = hindi_marks + english_marks + math_marks
        percentage = (total / 300) * 100
        
        student = {
            "name": name,
            "student_id": student_id,
            "hindi_marks":hindi_marks,
            "english_marks":english_marks,
            "math_marks":math_marks,
            "total_marks": total,
            "percentage": f"{percentage:.2f}%"
        }
        data.append(student)
        
        
        with open("project.json","w") as file:
            json.dump(data,file, indent=4)
            print("\n========== ALL STUDENTS DATA ==========")
            print("id               :", student_id)
            print("\nStudent Name   :", name)
            print("Hindi_marks      :", hindi_marks)  
            print("english_marks    :", english_marks) 
            print("math_marks       :", math_marks) 
            print("Total Marks      :", total)
            print("Percentage       :", f"{percentage:.2f}%") 

               
            
             
    
add_students()


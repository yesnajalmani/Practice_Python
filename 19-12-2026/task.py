import json
path=r"C:\Users\hp\PracticePythone\19-12-2026\task.json"

def student_data():
    try:
    
        with open(path,"r") as file:
            data=json.load(file)
        
        count=len(data)+100
        
        i=int(input("how many students are registered : "))
        for i in range(i):
            while True:
                name=input("enter your name : ")
                english_marks=int(input("enter your english marks : "))
                hindi_marks=int(input("enter your hindi marks : "))
                maths_marks=int(input("enter your maths marks : "))
                percentage=(english_marks + hindi_marks + maths_marks)/3
                print(f"percentage : {percentage:.2f}%" )
                hobby= input("enter your hobby : ")
                print("Student data saved successfully!",i+1)
                break
                
            user={
                "id":count+1,
                "name":name, 
                "engilsh_marks":english_marks,
                "hindi_marks":hindi_marks,
                "maths_marks":maths_marks,
                "percentage":f"{percentage:.2f}%",
                "hobby":hobby
            }
            data.append(user)
            with open(path,"w") as file:
                json.dump(data,file,indent=4)
    except Exception as e:
        print("error : ",e)
student_data()
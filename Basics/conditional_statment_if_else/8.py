gender=input("gender")
age=int(input("age"))
if gender=="female":
    print("ticket is free")
else :
    if age<5 :
        print("ticket is free")
    elif age >= 60 :
        print("ticket is discount")
    elif age<12 :
        print("ticket is half")
    else :
        print("ticket is full")
      
       
        
   
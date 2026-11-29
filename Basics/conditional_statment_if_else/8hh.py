gender=input("gender>>")
age=int(input("age"))
if gender=="female":
    print("ticket is free")
else :
    if age<5:
        print("ticket is free")
    elif age>=60:
        print("ticket is discount")
    else:
        print("pay full price")
       
time=int(input("time>>"))
if time==8:
    print("it is breafast time")
elif time==13:
    print("it is a lunch time")
elif time==20:
    print("it is a dinner time")
else:
    print("it is not meal time")

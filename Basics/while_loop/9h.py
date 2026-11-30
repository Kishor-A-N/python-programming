i=10
while i>=1:
    
         print(i)
         i-=1
             
         
print("happy new year")
         
         
         
i = 1
total = 0

while i <= 100:
    
    total += i
    i += 1

print("Sum of all numbers:", total)       



seat=50

while seat>0:
    print(f"{seat} seat available")
    booking=input("do you want to book a seat?").lower()
    if (booking=="yes"):
        ticket=int(input("number of ticket"))
        seat -=ticket
        print("seat is booked")

    else :
        print("no seat is booked")
        
        
print("all seat are booked")




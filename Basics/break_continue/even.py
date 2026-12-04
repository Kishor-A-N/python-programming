snum=int(input("enter a range is start number "))
enum=int(input("enter a range is end number"))

for i in range(snum,enum+1):
    if i%2!=0:
        continue
    print(i)
    

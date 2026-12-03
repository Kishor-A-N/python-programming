
def prime_num(num):
    if num<=1:
        print("it is not a prime number")
    else:
        for i in range(2,num):
            if num%i==0:
                print("it is not a prime number")
                break
        else:
            print("it is a prime number")
            
n=int(input("enter a num:"))
prime_num(n)
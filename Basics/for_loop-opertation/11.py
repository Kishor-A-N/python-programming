
# sum=0
# for i in range(1,11):
#     sum +=i
    
# print(sum)

l=[1,2,3,4,5]
dl=[]
for num in l:
    dl.append(num*2)#doubling the numbers
print(dl)   

l=[1,2,3,4,5]
dl=[num**3 for num in l]#list compression

print(dl)

subjectmarks={"NA":15,"SIGNALS":15,"AC":10,"maths":15}
for subject,marks in subjectmarks.items():
    print(f"{subject}-{marks}")
    
    
    
    
subject=["NA","SIGNALS","AC"]
marks=[15,15,10]
subjectmarks={}
for i in range(len(subject)):
    subjectmarks[subject[i]]=marks[i]
    
print(subjectmarks)    

l=[x for x in range(1,11)]
dl=[x**2 for x in l if x%2!=0]
print(dl)

subject={"NA","SIGNALS","AC"}
value={subject:len(subject) for subject in subject}
print(value)
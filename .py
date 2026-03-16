#number
n = int(input("Enter n: "))
for i in range(n+1):
    for j in range(n):
        print(i, end='')
    print()
    
 
 
#star
n = 4
for i in range(1,n+1):
    for j in range(i):
        print("*",end='')
    print()
    
    
#bottom star
n = 4
for i in range(1,n+1):
    for j in range(i,n+1):
        print("*",end='')
    print()



#numbers
n = int(input("Enter the number: "))
for i in range(1, n+1):
    for j in range(1, i+1):
        print(i, end='')
    print()

num = int(input())
for i in range(1,num+1):
    for j in range(1, num+1):
        if(i*j < 10):
            print(i*j, end="")
        else:    
            print(i*j %10, end="")
    print()
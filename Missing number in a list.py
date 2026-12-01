num=list(map(int,input().split()))
for i in range(1,len(num)+2):
    if i not in num:
        print("",i)

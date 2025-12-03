def oddoccur(arr):
    result=0

    for x in arr:
        result=result ^ x
     
    return result

arr=[]
n=int(input("enter the array size"))

while(n):
    num=int(input("enter a number"))
    arr.append(num)
    n-=1

print("the odd occuring number is ",oddoccur(arr))

a=[5,6,5,6,8]
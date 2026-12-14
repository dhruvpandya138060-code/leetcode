def power (x,n):
    if(n==0):
        return 1
    temp=power(x,n//2)
    if(n%2==0):
        return(temp*temp)
    else:
        return(x*temp*temp)
x,n=2,-9
if(n<0):
   print(1/power(x,-1*n))
else:
   print(power(x,n))





def minmax(arr,start,end):
    minmax(arr,start,mid)#left
    minmax(arr,mid,end)#right

if min 1 < min 2
       final_min=min1
else :
    final

max 1< max 2
       final_max = max2



















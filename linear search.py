def linearsearch(arr,key):
    for i in range(len(arr)):
        if(arr[i]==key):
            return i
    return -1


arr=[4,2,7,9,4,2,6,9,4,2]
key=6
result=linearsearch(arr,key)
if(result==-1):
    print("Element not found")
else:
    print("Element found at:",result)
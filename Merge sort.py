def merge (A,B):
    n1=len(A)
    n2=len(B)
    merged=[0]*(n1+n2)
    i,j,k=0,0,0
    while(i<n1 and j<n2):
        if(A[i]<B[j]):
            merged[k]=A[i]
            j=j+1
            k=k+1
        else:
            merged[k]=B[j]
            j=j+1
            k=k+1
    while(i<n1):
        merged[k]=A[i]
        i=i+1
        k=k+1
    while(j<n2):
        merged[k]=B[j]
        j=j+1
        k=k+1
    return merged


A=[2,3,4,5,6,7,8]
B=[1,3,5,9,11]
print(merge(A,B))



def insertion(a):
    i=1
    while i<len(a):
        j=i
        while j>0 and a[j]<a[j-1]:
            a[j],a[j-1]=a[j-1],a[j]
            j-=1
        i+=1
    print(a)
insertion([1,2,3,1,4,5,2])


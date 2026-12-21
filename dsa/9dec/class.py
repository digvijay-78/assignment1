bx=list(map(int, input("enter the list element with spaces: ").split()))
def bubble(a):
    for i in range(len(a)-1):
        swap=False
        for j in range(len(a)-1-i):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
                swap=True
        if swap==False:
            break
    return a
b=bubble(bx)
print(b)

def whilebubble(a):
    i=0
    while i<len(a)-1:
        swap=0
        j=0
        while (j <len(a)-1-i):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
                swap=True
            j+=1
        if swap==False:
            break
        i+=1
    return a
wb=whilebubble(bx)
print(wb)



def selection(a):
    for i in range(len(a)-1):
        m=i
        for j in range(i+1,len(a)):
            if a[j]<a[m] :
                m=a[j]
        a[i],a[m]=a[m],a[i]
    return a
print(selection(bx))
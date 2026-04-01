import random
import time
import statistics

def bubblesort(a):
    a=a[:]
    n=len(a)
    for i in range(n):
        for j in range(n-i-1):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
    return a

def insertionsort(a):
    a=a[:]
    for i in range(1,len(a)):
        key=a[i]
        j=i-1
        while j >= 0 and a[j]>key:
            a[j+1]=a[j]
            j-=1
        a[j+1]=key
    return a

def selectionsort(a):
    a=a[:]
    n=len(a)
    for i in range(n):
        minidx=i
        for j in range(i+1,n):
            if a[j]<a[minidx]:
                minidx=j
        a[i],a[minidx]=a[minidx],a[i]
    return a

def mergesort(a):
    if len(a)<=1:
        return a
    mij=len(a)//2
    st=mergesort(a[:mij])
    dr=mergesort(a[mij:])
    rez=[]
    i=j=0
    while i<len(st) and j<len(dr):
        if st[i]<dr[j]:
            rez.append(st[i]); i+=1
        else:
            rez.append(dr[j]); j+=1
    rez+=st[i:]
    rez+=dr[j:]
    return rez

def quicksort(a):
    if len(a)<=1:
        return a
    pivot=a[len(a)//2]
    st=[x for x in a if x < pivot]
    mij=[x for x in a if x == pivot]
    dr=[x for x in a if x > pivot]
    return quicksort(st)+mij+quicksort(dr)

def countingsort(a):
    if not a:
        return []
    mn,mx=min(a),max(a)
    count=[0]*(mx-mn+1)
    for x in a:
        count[x-mn]+=1
    rez = []
    for i, c in enumerate(count):
        rez.extend([i+mn]*c)
    return rez

ALGORITHMS = {
    "Bubble": bubblesort,
    "Insertion": insertionsort,
    "Selection": selectionsort,
    "Merge": mergesort,
    "Quick": quicksort,
    "Counting": countingsort
}

def randomlist(n):
    return [random.randint(0, n) for _ in range(n)]

def sortedlist(n):
    return list(range(n))

def reverselist(n):
    return list(range(n, 0, -1))

def nearlysorted(n):
    a=list(range(n))
    for _ in range(max(1,n//20)):
        i,j=random.randint(0, n - 1),random.randint(0, n - 1)
        a[i],a[j]=a[j],a[i]
    return a

def flatlist(n):
    return [random.randint(0, 5) for _ in range(n)]

DATA_TYPES = {
    "random": randomlist,
    "sorted": sortedlist,
    "reverse": reverselist,
    "nearly": nearlysorted,
    "flat": flatlist
}

def measure(func, data):
    t0=time.perf_counter()
    func(data)
    return time.perf_counter()-t0

def runtests():
    sizes=[10, 50, 100, 1000, 5000, 10000]
    with open("rezultate.txt", "w", encoding="utf-8") as f:
        f.write("Observatie importanta:\n")
        f.write("Nu au fost testate liste de ordinul zecilor sau sutelor de milioane de elemente.\n")
        f.write("Motivul este limitarea hardware (memorie RAM si timp de executie).\n")
        f.write("Algoritmii de complexitate O(n^2) (Bubble, Insertion, Selection)\n")
        f.write("devin impracticabili chiar si pentru n = 100.000.\n")
        f.write("De aceea, testele au fost realizate pana la valori de ordinul miilor sau zeciilor de mii.\n")
        for dtype in DATA_TYPES:
            f.write(f"\nTip date: {dtype}\n")
            for n in sizes:
                data = DATA_TYPES[dtype](n)
                f.write(f"\n n = {n}\n")
                for name, func in ALGORITHMS.items():
                    if n > 10000 and name in ["Bubble", "Insertion", "Selection"]:
                        continue
                    times = []
                    for _ in range(5):
                        times.append(measure(func, data))
                    f.write(f"{name:10s}: {statistics.mean(times):.6f} sec\n")

if __name__ == "__main__":
    runtests()
    print("Rezultatele au fost salvate in rezultate.txt")
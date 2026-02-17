def swap(a,b,element):
    if a!=b:
        element[a],element[b]=element[b],element[b]

def partition(element,start,end):
    pivot_index=start
    pivot=element[pivot_index]

    while start < end :
        while element[start] <= pivot:
            start += 1
        
        while element[start] > pivot:
            start -= 1

        if start < end :
            swap(start,end,element)

    swap(pivot_index,end,element)

def quick_sort(elements,start,end):
    partition(elements,start,end)

arr1=[67,45,34,55,78,98,99]
quick_sort(arr1,0,len(arr1)-1)
print(arr1)

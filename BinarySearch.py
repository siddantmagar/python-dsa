def binarysearch(element,key):
    f=0
    low=0
    high=len(element) - 1
    while low <= high :
        midd= (low + high) // 2
        mid=int(midd)
        if element[mid] == key :
            return mid
            f=1

            break
        if element[mid] < key :
            low= mid + 1
        else :
            high = mid -1

    # if f == 1:
    #     print("Item Found")
    # else :
    #     print("not found")
    
def FindAllOcurrence(element,key):
    v1=binarysearch(element,key)
    indices=[v1]
    i=v1-1
    while i >= 0 :
        if element[i] == key :
            indices.append(i)
        else :
            break
        i= i - 1

    j=v1 + 1
    while j <= len(element):
        if element[j]==key:
            indices.append(j)
        else:
            break
        j= j + 1
    return sorted(indices)


arr1=[1,2,3,4,6,6,6,6,7,8,9,10]
key=6
print(len(arr1))
print("Found At ",binarysearch(arr1,key))
print("Found At ",FindAllOcurrence(arr1,key))

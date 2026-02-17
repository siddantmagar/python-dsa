def bubblesort(arr,n):
    for i in range(0,n-1):
        for j in range (0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]= arr[j+1], arr[j]

def bubble_sort(element,key):
    n=len(element)
    for i in range(0,n-1):
        for j in range(0,n-i-1):
            if element[j][key] > element[j+1][key]:
                element[j][key],element[j+1][key]=element[j+1][key],element[j][key]

elements = [
        { 'name': 'kathy',  'transaction_amount': 200,  'device': 'vivo'},
        { 'name': 'dhaval', 'transaction_amount': 400,  'device': 'google pixel'},
        { 'name': 'aamir',  'transaction_amount': 800,  'device': 'iphone-8'},
        { 'name': 'mona',   'transaction_amount': 1000, 'device': 'iphone-10'},
    ]

bubble_sort(elements,'transaction_amount')
print(elements)


# arr1=[42, 7, 119, 3, 98, 56, 14, 87, 150, 22, 65, 9, 101, 34, 76,
#  5, 140, 28, 93, 61, 118, 44, 2, 79, 136, 18, 67, 111, 90, 53,
#  31, 145, 84, 6, 72, 129, 25, 99, 12, 57, 138, 63, 105, 40,
#  91, 16, 121, 69, 132, 27, 48, 114, 8, 73, 146, 35, 104, 59,
#  20, 86, 141, 46, 11, 95, 68, 130, 24, 50, 117, 33, 82, 147,
#  15, 97, 64, 109, 4, 74, 135, 21, 60, 116, 38, 92, 10, 52,
#  125, 30, 88, 139, 41, 70, 149, 26, 106, 58, 17, 83, 123,
#  49, 96, 1, 80, 131, 36, 102, 66, 143, 23, 112, 55, 94,
#  134, 19, 71, 120, 45, 144, 29, 85, 108, 62, 137, 47, 100,
#  13, 78, 122, 54, 110, 32, 89, 148, 37, 103, 75, 115, 43,
#  128, 81, 142, 51, 126, 39, 107, 124, 77, 133, 141]
# n=len(arr1)
# bubblesort(arr1,n)
# print(arr1) 

# print("\n")

# arr2=[
#     "zebra","apple","monkey","dog","cat","lion","tiger","bear","elephant","fox",
#     "grape","banana","orange","mango","kiwi","peach","plum","pear","cherry","fig",
#     "pizza","burger","pasta","biryani","samosa","sandwich","noodles","fries","taco","shawarma",
#     "idli","dosa","paratha","pavbhaji","vadapav","momoes","roll","salad","soup","cake",
#     "python","java","cpp","javascript","html","css","react","node","django","flask",
#     "linux","windows","macos","ubuntu","debian","fedora","arch","kali","mint","centos",
#     "table","chair","sofa","bed","almirah","desk","shelf","lamp","fan","mirror",
#     "car","bike","bus","train","metro","flight","ship","boat","scooter","truck",
#     "red","blue","green","yellow","black","white","purple","pink","orange_color","brown"
# ]
# n=len(arr2)
# bubblesort(arr2,n)
# print(arr2)
# EXC 1:
from collections import deque
s1=deque()
v1 = "We will conquere COVID-19"

for char in v1:
    s1.append(char)

print(s1)

revere=''
while s1:
    revere += s1.pop()

print(revere)


#EXC 2:
def is_balanced(impr):
    s2=deque()
    pairs = {')': '(', '}': '{', ']': '['}

    for char in impr:
        if char in "[({" :
            s2.append(char)
        elif char in "]})":
            if len(s2)==0:
                return False
            if s2.pop() != pairs[char]:
                return False
    return len(s2)==0


    
is_balanced("({a+b})") 
print(is_balanced("[(a+b)")) 
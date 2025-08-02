#largest number in a array or list
l=[int(i) for i in input().split()]
ma=l[0]
for i in l:
    if i>ma:
        ma=i
print(ma)
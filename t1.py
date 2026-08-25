n=[1,2,3,4,5,6,6,5,7,8,9]
duplicates=[ ]
for i in n:
    if n.count(i)>1 and i not in duplicates:
        duplicates.append(i)
print ("duplicates", duplicates)

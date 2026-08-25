dict1={"A":5,"B":6,"C":7}

dict2={"B":5,"C":6,"D":7}
result=dict1.copy()
for key,value in dict2.items():
    if key in result:
        result[key]+=value
    else:
        result[key]=value
print(result)

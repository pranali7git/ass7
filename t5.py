numbers=[1,2,3,3,65,4,5,6,9,6,3]
freq={}
for num in numbers:
    freq[num]=freq.get(num,0)+1
    mfreq=max(freq,key=freq.get)
print("most frequent",mfreq)

numbers=[10,20,30,40,50]
k=4
k=k%len(numbers)
rotated=numbers[-k:]+numbers[:-k]
print("rotated list",rotated)

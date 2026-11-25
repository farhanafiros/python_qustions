#Question: Calculate the prefix sum of an array.
num= [8, 20, 12, 40]
#out: [8, 28, 40, 80]
arr = [8, 20, 12, 40]

total = 0
result = []

for i in range(len(arr)):
    total = total + arr[i]
    result.append(total)

print(result)
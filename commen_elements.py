#Ques : Find common elements between three arrays.
#inp : first = [8,3,7,1] , second = [9,2,7,8], third = [9,7,8,2]
#out: [8,7]
first = list(map(int,input("enter elements:").split()))
print(first)
second= list(map(int,input("enter elements:").split()))
print(second)
third = list(map(int,input("enter elements:").split()))
print(third)
result =[]
for num in first:
    if num in second and  num in third:
        result.append(num)
print(num)



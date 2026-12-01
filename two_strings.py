# Today's question: Check if two strings are anagrams.

# Inp : s1 = "Silent", s2 = "Listen"
# Out: True

# Inp : s1 = "Hey", s2 = "Hi"
# Out: False
s1 = "Silent" 
s2 = "Listen"


s1 = list("Silent".lower())
s2 = list("Listen".lower())

for i in range(len(s1)):
    for j in range(len(s1) - 1 - i):
        if s1[j] > s1[j + 1]:
            s1[j], s1[j + 1] = s1[j + 1], s1[j]

s2.sort()

if s1 == s2:
    print("True")
else:
    print("False")
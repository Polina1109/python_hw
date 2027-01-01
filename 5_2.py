a = input()
c = 0 #гласных
v = 0 #всего
for i in a:
    v += 1
    if i == "a" or i == "e" or i =='i' or i == 'o' or i == 'u':
        c += 1
sog = v - c
print(sog, c)
for i in "aeiou":
    print(a.count(i) or False)





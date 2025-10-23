file1 = open("input2.txt", "r")
lines = file1.readlines()
file2 = open("output2.txt", "w")
workers = int(lines[0][2])
# print(workers)
n1 = 0
list1 = []
dicct = {}

for i in range(1, workers+1):
    dicct[i] = []

for i in range(1, len(lines)):
    new_line = lines[i].split()
    n = int(new_line[1])
    m = int(new_line[0])
    list1.append([n, m])
# print(l1)
list1.sort()
dicct[1].append(list1[0][::-1])


for j in range(1, len(list1)):
    req = list1[j][::-1]
    for i in list(dicct.keys()):
        if dicct[i] == []:
            dicct[i].append(req)
            break
        else:
            if dicct[i][-1][-1] <= req[0]:
                dicct[i].append(req)
                break

count = 0
list4 = []
for i in list(dicct.values()):
    # print(i)
    list4.append(len(i))

for i in list4:
    count += i
str2 = str(count)
file2.write(str2)
file1 = open("input1.txt", "r")
lines = file1.readlines()
file2 = open("output1.txt", "w")
list1 = []
list2 = [] 
num1 = 0

for i in range(1, len(lines)):
    val = lines[i].split()
    list1.append([int(val[1]), int(val[0])]), 
list1.sort()

in1 = []
in2 = []
for i in list1:
    in1.append(i[0]) 
    in2.append(i[1])

for k in range(len(in1)):
    if in1[k - 1] <= in2[k]:
        list2.append([str(in2[k]), str(in1[k])])
        num1 += 1

    elif k == 0:
        list2.append([str(in2[0]), str(in1[0])])
        num1 += 1

    else:
        in1[k] = int(list2[-1][1])
        in2[k] = int(list2[-1][0])

len1 = str(len(list2)) + "\n"
file2.write(len1)
for i in list2:
    s1 = i[0]
    s2 = i[1]
    file2.write(s1 + " " + s2 + "\n")
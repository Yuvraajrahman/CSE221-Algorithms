file1 = open('input3.txt', 'r')
file2 = open('output3.txt', 'w')
lines = file1.readlines()
# print(lines)
work_num = int(lines[0])
time1= []
time_line = lines[1].split()
for n in time_line: 
    n = (int(n))
    time1.append(n)
time1.sort()
seq = lines[2]
# print(lines)
 
new_seq = ""
Jill = []
dict1 = {"J":[], "j":[]}

J = 0
j = 0

for n in range(len(seq)):
    if seq[n] == 'J':
        dict1['J'].append(time1[0])
        new_seq = new_seq+str(time1[0])
        # print(new_seq)
        Jill.append(time1[0])
        time1.pop(0)

    else:
        n1 = max(Jill)
        if n1 not in dict1['j']:
            dict1['j'].append(n1)
            new_seq = new_seq + str(n1)
            # print(new_seq)
            Jill.remove(n1)

list2 = list(dict1.keys())
for n in list2:
    for m in dict1[n]:
        if n == "j":
            j += m
        else:
            J += m
            
file2.write(str(new_seq) +'\n')
file2.write( "Jack will work for " + str(J) + " hours"  + "\n")
file2.write("Jill will work for " + str(j) + " hours" )
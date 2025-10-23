file1 = open('input4.txt','r')
file2 = open('output4.txt', 'w')
arr1 = file1.readlines()

str1 = ''
for i in arr1:

  arr2 = i.split()

  m = int(i[0])
  n = int(arr2[1])

  count = 0
  
  for k in range(m,n):
    if (k*k) <= n:
      count += 1
      
  count2 = str(count)
  print(count2)
  
 
  file2.write(count2)
  file2.write('\n')

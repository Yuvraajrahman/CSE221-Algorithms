matrix_a = [[12,7,3],[4 ,5,6],[7 ,8,9]]
matrix_b = [[5,8,1],[6,7,3],[4,5,9]]

len_a = len(matrix_a)
len_b = len(matrix_b)

output_c=[[0,0,0],[0,0,0],[0,0,0]] # 0 matrix



for i in range(len_a):                                  #time - n
   
   for j in range(len(matrix_b[0])):                    #time - n
    
       for k in range(len_b):                           #time - n
           mul_ab = matrix_a[i][k] * matrix_b[k][j]
           output_c[i][j] += mul_ab

#so, time complexity = O(n*n*n) = O(n^3)

print(output_c)

def newbubble(arr, len1):
    flag = 1
    if flag == 1:
        for i in range(len1 -1):
            flag = -1
            for j in range(len1 -1):
                if arr[j]>arr[j+1]:
                    temp = arr[j]
                    arr[j] = arr[j+1]
                    arr[j+1]= temp 
                    flag = 1
    return arr
            
    
    
    
    
arr = [1,5,4,7, 9, 2]
len1 = len(arr)
print(newbubble(arr, len1))
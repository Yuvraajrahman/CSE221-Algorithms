def selectionSort(array, size):
       
    for step in range(size):
        min_idx = step

        for i in range(step + 1, size):
            if array[i] < array[min_idx]:
                min_idx = i
         
        # put min at the correct position
        (array[step], array[min_idx]) = (array[min_idx], array[step])

input1 = str(53)
# str(input("Enter size of elements, and number of choice: "))
for i in input1:
    store = list(i.split(''))
size = int(store[0])

ch = int(store[1])
print(size,ch)
arr1 = []
for i in range(size):
    arr1[i] = input("enter elements of size ",size," : ")
    
print(arr1)
selectionSort(arr1, size)
print('Sorted Array in Ascending Order:')
print(arr1)
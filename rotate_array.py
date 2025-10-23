arr=[]

n=int(input("Enter the number of terms:"))
for i in range(n):
    ele=int(input())
    arr.append(ele)
k=int(input("Enter the term of rotation of the array:"))



#Rotate the given array by n times toward left    
for i in range(0, k):    
    #Stores the first element of the array    
    first = arr[0];    
        
    for j in range(0, len(arr)-1):    
        #Shift element of array by one    
        arr[j] = arr[j+1];    
            
    #First element of array will be added to the end    
    arr[len(arr)-1] = first;    
     
print();    
print(arr)     
#Displays resulting array after rotation    
print("Array after left rotation: ");    
for i in range(0, len(arr)):    
    print(arr[i])    

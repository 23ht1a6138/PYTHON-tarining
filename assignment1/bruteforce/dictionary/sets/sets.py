perfix sum formula
sum = prefix[R]-prefix[L-1]

find the 1 to 3



    arr = [2,4,1,7,3]
           0,1,2,3,4


 calculate the prefix 
prefix[i] = prefix[i-1]



index    arr[i]   prefix[i]
0         2         2
1         4         2+4=6         
2         1         6+1=7
3         7         7+7=14
4         3         14+3=17






'''
arr = [2,4,1,7,3]

n = len(arr)

#create a prefix array
prefix = [0]*n

#[0,0,0,0,0]
 prefix[0] = arr[0] 

#[2,0,0,0,0]

#Builed the prefix sum
for i in rang(1,n):
      prefix[i] = prefix[i-1]+arr[i]
      print[prefix]

      L = 1
      R = 3
     
      #range sum
      if L == 0:
           answer = prefix[R]

      else:
           answer = prefix[R] - prefix[L-1]
           print(answer)
       

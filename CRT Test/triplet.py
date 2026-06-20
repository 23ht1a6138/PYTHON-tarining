'''      
         0 1 2 3  4  5  
nums = [-1,0,1,2,-1,-4]
         i l
result : -1,0,1
         -1,-1,2


'''

n = int(input())
nums = list(map(int,input().split())
            
nums.sort()            
for i in range(n-2):
      #skip the duplicate elements
      if i > 0 and nums == nums[i-1]:
          continue

    left = i+1
    right = n-1
    while left < right:
       total = nums[i]+nums[left]+nums[rihgt]
                                       
       if total == 0:
       print(nums[i],nums[left],nums[right])
       left +=1
       right -=1
       #skip the duplicates
       while left < right and nums[right] ==nums[right+1]:
            right -=1

        elif total<0:
            



                                                                           
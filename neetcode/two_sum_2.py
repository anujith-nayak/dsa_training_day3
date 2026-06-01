def two_sum(nums,target):
    left,right=0,len(nums)-1
    while left<right:
        sum=nums[left]+nums[right]
        if sum==target:
            return [left+1,right+1]
        elif sum<target:
            left=left+1
        else:
            right=right-1
    return[]


print(two_sum([1,2,3,4],3))

# assert two_sum([1,2,3,4],3)==[1,2]
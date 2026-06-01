def LCS(nums):
    numset=set(nums)
    longest=0

    for num in numset:
        if num-1 not in numset:
            length=0
            while num+length in numset:
                length=length+1
                longest=max(length,longest)

    return longest


print(LCS([2,20,4,10,3,4,5]))

assert LCS([2,20,4,10,3,4,5])==4
print("all passed")
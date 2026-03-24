def twin(nums):
    count = 0
    for i in range(len(nums) -1):
        if nums[i] % 2 == 1 and nums[i+1] - nums[i] == 2:
            count +=1
    return count
        

print(twin([1, 3, 5, 7, 9, 11, 14, 15, 16, 1]))

nums = [1,2,3]
sum = 0
sum_odd = 0

for num in nums:
    if num % 2 != 0:
        sum += 1
        sum_odd += num

if sum == 0:
    print(-1)
else:
    print(sum)
    print(sum_odd)
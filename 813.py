num = 12
rev_num = int(str(num)[::-1])
count = 0

for i in range(1,rev_num+1):
    if rev_num % i == 0:
        count += 1

print(count,rev_num)
num = input("enter num: ")
rev_num = int(str(num)[::-1])
count = 0

for i in range(1,round(rev_num**(0.5))+1):
    if rev_num % i == 0:
        if i**2 == rev_num:
            count += 1
        else:
            count += 2

print(rev_num , count)
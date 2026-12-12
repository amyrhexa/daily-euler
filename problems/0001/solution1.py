total_sum = 0
limit = 1000

for number in range(1, limit):
    if number % 3 == 0 or number % 5 == 0:
        total_sum += number

print(total_sum)

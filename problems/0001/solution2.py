multiplier = 1
total_sum = 0
limit = 1000

while multiplier * 3 < limit or multiplier * 5 < limit:
    if multiplier * 3 < limit:
        total_sum += multiplier * 3

    if multiplier * 5 < limit and multiplier % 3 != 0:
        total_sum += multiplier * 5

    multiplier += 1

print(total_sum)

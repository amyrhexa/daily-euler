candidate = 2
remaining_number = 600851475143

while candidate * candidate <= remaining_number:
    if remaining_number % candidate == 0:
        remaining_number //= candidate
    else:
        candidate = 3 if candidate == 2 else candidate + 2

print(remaining_number)

primes = [2, 3]
target_count = 10_001
candidate = 5

while len(primes) < target_count:
    for prime in primes:
        if candidate % prime == 0:
            break
    else:
        primes.append(candidate)

    candidate += 2

print(primes[-1])

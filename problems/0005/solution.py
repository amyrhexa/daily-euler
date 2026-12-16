def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


result = 1

for num in range(1, 21):
    result = lcm(result, num)

print(result)

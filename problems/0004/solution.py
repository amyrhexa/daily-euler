largest_palindrome = 1

for first_number in range(999, 99, -1):
    if first_number * first_number < largest_palindrome:
        break

    for second_number in range(first_number, 99, -1):
        product = first_number * second_number

        if product <= largest_palindrome:
            break

        product_string = str(product)

        if product_string == product_string[::-1]:
            largest_palindrome = product

print(largest_palindrome)

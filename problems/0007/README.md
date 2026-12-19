# Problem 7

## Problem

By listing the first six prime numbers (2, 3, 5, 7, 11, and 13), we can see that the 6th prime number is 13.

What is the 10,001st prime number?

## Approaches

Start by initializing a list with the first two prime numbers, 2 and 3. Then, generate odd candidate numbers starting from 5 and check whether each candidate is divisible by any previously identified prime number. If a divisor is found, the candidate is not prime, so move to the next odd number. Otherwise, append the candidate to the list of primes. Continue this process until the list contains 10,001 prime numbers, then print the last element, which is the 10,001st prime.

## Result

**Answer:** 104743

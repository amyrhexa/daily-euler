# Problem 3

## Problem

The prime factors of 13195 are 5, 7, 13, and 29.

What is the largest prime factor of the number 600851475143?

## Approaches

The process starts with 2 and checks whether it divides the number. If it does, the number is divided by 2, and the process repeats until it is no longer divisible.

If the number is not divisible by the current candidate, the next candidate is tested. After checking 2, only odd numbers need to be checked because even numbers cannot be prime (except 2).

The process continues until the square of the current candidate is greater than the remaining number. At this point, the remaining number must be prime and is the largest prime factor.

## Result

**Answer:** 6857

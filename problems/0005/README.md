# Problem 5

## Problem

2520 is the smallest number that can be divided by every integer from 1 to 10 without leaving a remainder.

What is the smallest positive number that is divisible by all the integers from 1 to 20 without leaving a remainder?

## Approaches

Calculate the smallest number divisible by all integers from 1 to 20 using the Least Common Multiple (LCM). First, find the Greatest Common Divisor (GCD) of two numbers using the Euclidean algorithm, then use it to calculate their LCM. Start with a result of 1 and calculate the LCM of the result and each number from 1 to 20. After processing all numbers, the result will be the smallest number divisible by every integer in that range.

## Result

**Answer:** 232792560

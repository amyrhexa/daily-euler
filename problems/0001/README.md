# Problem 1

## Problem

If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6, and 9. The sum of these multiples is 23.
Find the sum of all the multiples of 3 or 5 below 1000.

## Approaches

### First Approach

Use a for loop to check every number below 1000. If a number is divisible by 3 or 5, add it to the total sum.

### Second Approach

Use a while loop to generate multiples of 3 and 5 using a multiplier. To avoid counting duplicates, skip multiples of 5 when the multiplier is also divisible by 3.

## Result

**Answer:** 233168

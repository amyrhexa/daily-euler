# Problem 6

## Problem

The sum of the squares of the first ten natural numbers is:
1² + 2² + ... + 10² = 385.

The square of the sum of the first ten natural numbers is:
(1 + 2 + ... + 10)² = 55² = 3025.

Hence, the difference between the square of the sum and the sum of the squares is 3025 − 385 = 2640.
Find the difference between the sum of the squares of the first one hundred natural numbers and the square of their sum.

## Approaches

### First Approach

Use sum() with generator expressions to calculate the sum of squares and the square of the sum separately. This approach has O(n)

### Second Approach

Use the arithmetic series formula to calculate the sum of integers and the sum-of-squares formula to calculate the sum of their squares. This avoids iteration and calculates the result directly, with O(1)

## Result

**Answer:** 25164150

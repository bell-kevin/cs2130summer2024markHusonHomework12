/*
 * Kevin Bell
 * Program - Number Theory: Identifying Primes and Euclid's GCD
 * CS 2130
 * Dr. Mark Huson
 * File: cs2130kevinBellHomework12.c
 * This program looks at the Number Theory problems of prime numbers,
 * the greatest common divisor, and the least common multiple.
 */

#include <stdio.h>
#include <stdbool.h>
#include <math.h>

// Function to check if a number is prime
bool is_prime(int n) {
    if (n <= 1) return false;
    if (n <= 3) return true;
    if (n % 2 == 0 || n % 3 == 0) return false;
    for (int i = 5; i * i <= n; i += 6) {
        if (n % i == 0 || n % (i + 2) == 0) return false;
    }
    return true;
}

// Function to compute the greatest common divisor using Euclid's algorithm
int gcd(int a, int b) {
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

// Function to compute the least common multiple
int lcm(int a, int b) {
    return a * b / gcd(a, b);
}

int main() {
    printf("This program reads in two integers and determines if they are prime.\n");
    printf("It then computes the greatest common divisor of the two integers using Euclid's Algorithm.\n\n");

    int a, b;
    printf("Enter the first integer: ");
    scanf("%d", &a);
    printf("Enter the second integer: ");
    scanf("%d", &b);

    printf("\nResults:\n");
    printf("%d is %sa prime number.\n", a, is_prime(a) ? "" : "not ");
    printf("%d is %sa prime number.\n", b, is_prime(b) ? "" : "not ");

    int gcd_ab = gcd(a, b);
    int lcm_ab = lcm(a, b);

    printf("The gcd(%d, %d) is %d.\n", a, b, gcd_ab);
    printf("The lcm(%d, %d) is %d.\n", a, b, lcm_ab);

    return 0;
}
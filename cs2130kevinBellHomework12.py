# Kevin Bell
# Program - Number Theory: Identifying Primes and Euclid's GCD
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework12.py
# This program looks at the Number Theory problems of prime numbers, 
# the greatest common divisor, and the least common multiple.

# Function to check if a number is prime
def is_prime(n):
    # If the number is less than or equal to 1, it is not prime
    if n <= 1:
        return False
    # 2 and 3 are prime numbers
    if n <= 3:
        return True
    # If the number is divisible by 2 or 3, it is not prime
    if n % 2 == 0 or n % 3 == 0:
        return False
    # Check for factors up to the square root of the number
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    # If no factors found, the number is prime
    return True

# Function to compute the greatest common divisor using Euclid's algorithm
def gcd(a, b):
    # Continue until b becomes 0
    while b != 0:
        # Swap a and b with b and a mod b
        a, b = b, a % b
    # Return the gcd
    return a

# Function to compute the least common multiple
def lcm(a, b):
    # The lcm is the product of the numbers divided by their gcd
    return a * b // gcd(a, b)

# Main function
def main():
    print("\nThis program reads in two integers and determines if they are prime.")
    print("It then computes the greatest common divisor of the two integers using Euclid's Algorithm.\n")
    
    # Read the first integer
    a = int(input("Enter the first integer: "))
    # Read the second integer
    b = int(input("Enter the second integer: "))

    print("\nResults:")
    # Check if the first number is prime
    print(f"{a} is {'not ' if not is_prime(a) else ''}a prime number.")
    # Check if the second number is prime
    print(f"{b} is {'not ' if not is_prime(b) else ''}a prime number.")

    # Compute the gcd
    gcd_ab = gcd(a, b)
    # Compute the lcm
    lcm_ab = lcm(a, b)

    # Print the gcd and lcm
    print(f"The gcd({a}, {b}) is {gcd_ab}.")
    print(f"The lcm({a}, {b}) is {lcm_ab}.\n")

# Call the main function
if __name__ == "__main__":
    main()
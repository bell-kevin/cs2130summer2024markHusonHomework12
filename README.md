<a name="readme-top"></a>

# Program - Number Theory: Identifying Primes and Euclid's GCD

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework12/blob/main/Screenshot%20from%202024-06-20%2020-39-05.png)

Purpose:

To examine the properties of integers and the relationship between integers.  This program looks at the Number Theory problems of prime numbers, the greatest common divisor, and the least common multiple.
Details: 

For this program you will read in two numbers and determine the if either of the two are prime and then determine the greatest common divisor of the two numbers using Euclid's algorithm.  Finally use Theorem 5 on page 282 of the text to find the least common multiple of the two integers.

Write a C, C++, Python, or Java program that accepts two positive integers and determines whether each of them is prime, then computes the greatest common divisor (gcd) and least common multiple (lcm). 

Sample output from one implementation:

This program reads in two integers and determines if they are 
prime. It then computes the greatest common divisor of the 
two integers using Euclid's Algorithm.

          Enter the first integer: 414
          Enter the second integer: 662

          Results:
        414 is not a prime number.
        662 is not a prime number.
        The gcd(414, 662) is 2.
        The lcm(414, 662) is 137034.


When determining whether the integers are prime you should only check values up to the square root of the entered integer (e.g., for (i=2; i*i <= num; i++)).  You must use a version of the Euclidean algorithm when checking for the greatest common divisor (there are both iterative and recursive algorithms).

Hint:  Theorem 5 states that ab = gcd(a,b) * lcm(a*b).

Once you have tested your program, submit the source code on Canvas.
Primes, GCD, LCM		
Primes, GCD, LCM
Criteria	Ratings	Pts
Program compiles without errors
	
20 pts
Full Marks
16 pts
No more than 3 minor errors prevent compilation
8 pts
Major errors to correct to allow compilation
0 pts
No Marks
	
/ 20 pts
Program logic clear and concise
	
15 pts
Full Marks
10 pts
Overly complicated design or logically superfluous code
0 pts
No Marks
	
/ 15 pts
Program appropriately commented
	
15 pts
Full Marks
12 pts
Header complete but limited inline comments
6 pts
Header only with name, date, and class, and few inline comments
0 pts
No Marks
	
/ 15 pts
Program executes according to specifications
	
5 pts
Full Marks
0 pts
No Marks
	
/ 5 pts
Program input and output handled correctly and formatted neatly
	
10 pts
Full Marks
0 pts
No Marks
	
/ 10 pts
Prime numbers determined correctly
	
8 pts
Full Marks
0 pts
No Marks
	
/ 8 pts
Prime tests only factors up to the square root
	
7 pts
Full Marks
0 pts
No Marks
	
/ 7 pts
Greatest common divisor determined correctly
	
8 pts
Full Marks
0 pts
No Marks
	
/ 8 pts
Euclidean algorithm used for GCD
	
7 pts
Full Marks
0 pts
No Marks
	
/ 7 pts
Least common multiple determined correctly
	
5 pts
Full Marks
0 pts
No Marks
	
/ 5 pts

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

def main():
    x = int(input("Enter your number: "))
    if is_even(x):
        print("Your number is even")
    else:
        print("Your number is odd")


def is_even(n):
   return n % 2 == 0


main()
#Exceptiions
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            return int(input("Enter a number x: "))
        except ValueError:
            pass #used to silently move on without printing the exception error
            # print("X is not an integer")


main()
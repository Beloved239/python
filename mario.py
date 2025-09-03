def main():
    # print_column(3)
    # print_row(4)
    # print_square(5)
    # print_square2(5)

    height = int(input("Height: "))
    pyramid(height)


def print_column(height):
    for _ in range(height):
        print("#")


def print_row(width):
    print("?" * width)


#Approach 1
def print_square(size):
    for i in range(size):
        for j in range(size):
            print("#", end="")
        print()


def print_square2(size):
    for i in range(size):
        print("#" * size)


def pyramid(n):
    for i in range(n):
        print("#" * (i+1))

if __name__ == "__main__":
    main()
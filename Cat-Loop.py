def main():
    number = get_number()
    meow(number)

def get_number():
    while True:
        n = int(input("Enter a positive value: "))
        if n > 0:
            break
    return n

def meow(n):
    for _ in range(n):
        print("Meow")

main()












"""""
i = 0
while i < 3:
    print("Meow")
    i += 1


for _ in range(100):
    print("Meow", _)



print("Meow\n" * 30, end="")
"""""



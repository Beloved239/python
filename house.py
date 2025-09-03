name = input("What is your name? ")

match name.upper():
    case "OLUWATOBI" | "PELUMI" | "ADEWALE":
        print("Adebanjo")
    case "FOLUSHO":
        print("Ojo")
    case "TEMITOPE":
        print("Ajayi")
    case _:
        print("Who")
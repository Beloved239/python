print("Weight Converter Machine")

weight = float(input("Enter weight: "))

units = input("Enter units in (K)g or (L)bs: ")

while units.upper() not in ['K', 'L']:
    units = input("Please enter units in (K)g or (L)b. ")

if units.upper() == 'K':
    converted = weight / 0.45
    print("Weight in pounds is ", str(converted))
else:
    converted = weight * 0.45
    print("Weight in kilograms is ", str(converted))
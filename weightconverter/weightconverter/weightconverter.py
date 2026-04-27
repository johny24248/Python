weight = int(input('Weight'))
unit = input('(L)bs or (K)g: ')
if unit.upper() == "L":
    converter = weight * .45
    print(f"You are {converter} kilos")
else:
    converter = weight / .45
    print(f"You are {converter} pounds")
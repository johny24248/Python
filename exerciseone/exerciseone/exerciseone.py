weight = float(input("Enter your weight: "))
metric = input("Is that in (k)g or (l)bs? ")
if metric == "k":

    print("Your weight in pounds is: " , weight/2.20)
elif metric == "l":

    print("Your weight in kilograms is: " , weight* 2.20)

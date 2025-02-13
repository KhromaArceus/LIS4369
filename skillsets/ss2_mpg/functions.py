def get_requirements():
    print("\nMiles Per Gallon")
    print("Developer: Hayden M. Therrell\n")
    print("Program Requirements:"
          + "\n1. Convert MPG."
          + "\n2. Must use float data type for user input and calculation."
          + "\n3. Format and round conversion to two decimal places.")
    
def miles_per_gallon():
    print("\nInput:")
    miles = float(input("Enter miles driven: "))
    gallons = float(input("Enter gallons of fuel used: "))

    mpg = miles / gallons
    
    print("\nOutput:")
    print("{0:,.2f}{1}{2:,.2f}{3}{4:,.2f}{5}".format(miles, " miles driven and ", gallons, " gallons used = ", mpg, " MPG."))
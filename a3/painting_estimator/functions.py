def get_requirements():
    print("Developer: Hayden M. Therrell\n"
          + "\nProgram Requirements:\n"
          + "1. Calculate home interior paint cost (w/o primer).\n"
          + "2. Must use float data types.\n"
          + "3. Must use SQFT_PER_GALLON constant (350).\n"
          + "4. Must use iteration structure (aka loop).\n"
          + "5. Format, right-align numbers, and round to two decimal places.\n"
          + "6. Create at least five functions that are called by the program:\n"
          + "\ta. main(): calls two other functions: get_requirements() and estimate_painting_cost()\n"
          + "\tb. get_requirements(): displays the program requirements.\n"
          + "\tc. estimate_painting_cost(): calculates interior home paintin, and calls print functions.\n"
          + "\td. print_painting_esitmate(): display painting costs.\n"
          + "\te. print_painting_percentage(): displays painting costs percentages.\n")

SQFT_PER_GALLON = 350

def estimate_painting_cost():
    while True:
        # Input: get the total square footage, price per gallon, and hourly rate
        sq_ft = float(input("\nEnter total interior sq ft: "))
        price_per_gallon = float(input("Enter price per gallon paint: "))
        hourly_rate = float(input("Enter hourly painting rate per sq ft: "))

        # Calculate number of gallons needed
        num_gallons = sq_ft / SQFT_PER_GALLON

        # Calculate cost of paint and labor
        paint_cost = num_gallons * price_per_gallon
        labor_cost = sq_ft * hourly_rate

        # Calculate total cost
        total_cost = paint_cost + labor_cost

        # Call print functions to display the results
        print_painting_estimate(sq_ft, num_gallons, price_per_gallon, hourly_rate, paint_cost, labor_cost, total_cost)
        print_painting_percentage(paint_cost, labor_cost, total_cost)

        # Ask the user if they want to estimate another paint job
        another_job = input("\nEstimate another paint job? (y/n): ").lower()
        if another_job != 'y':
            print("\nThank you for using our Painting Estimator!")
            break

# Function to print painting estimate
def print_painting_estimate(sq_ft, num_gallons, price_per_gallon, hourly_rate, paint_cost, labor_cost, total_cost):
    print("\nItem               Amount")
    print(f"Total Sq Ft:       {sq_ft:,.2f}")
    print(f"Sq Ft per Gallon:  {SQFT_PER_GALLON:,.2f}")
    print(f"Number of Gallons: {num_gallons:.2f}")
    print(f"Paint per Gallon:  ${price_per_gallon:.2f}")
    print(f"Labor per Sq Ft:   ${hourly_rate:.2f}")
    print()

# Function to print painting cost percentages with aligned columns for amount and percentage
def print_painting_percentage(paint_cost, labor_cost, total_cost):
    paint_percentage = (paint_cost / total_cost) * 100
    labor_percentage = (labor_cost / total_cost) * 100

    print("\nCost               Amount               Percentage")
    print(f"Paint:             ${paint_cost:>8,.2f}              {paint_percentage:>6.2f}%")
    print(f"Labor:             ${labor_cost:>8,.2f}              {labor_percentage:>6.2f}%")
    print(f"Total:             ${total_cost:>8,.2f}              100.00%")
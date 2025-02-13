def get_requirements():
    print("\nIT/ICT Student Percentage")
    print("Developer: Hayden M. Therrell\n")
    print("Program Requirements:"
          + "\n1. Find number of IT/ICT students in class."
          + "\n2. Calculate IT/ICT Student Percentage"
          + "\n3. Must use float data type (to facilitate right-allignment)."
          + "\n4. Format, right-align numbers, and round to two decimal places.")
    
def student_percentage():
    # Input
    print("\nInput:")
    it_students = float(input("Enter number of IT students: "))
    ict_students = float(input("Enter number of ICT students: "))

    # Calculate
    total_students = it_students + ict_students
    it_percent = (it_students / total_students)
    ict_percent = (ict_students / total_students)

    # Output
    print("\nOutput:")
    print("{0}{1:>10,.2f}".format("Total Students: ", total_students))
    print("{0}{1:>13,.2%}".format("IT Students: ", it_percent))
    print("{0}{1:>12,.2%}".format("ICT Students: ", ict_percent))
try:
    remaining_capacity = input("Remaining Capacity: ")
    number_of_students = input("Number of Students: ")

    remaining_capacity = int(remaining_capacity)
    number_of_students = int(number_of_students)

except ValueError:
    print("Value Error! Please enter a valid number.")

else:
    if number_of_students > remaining_capacity:
        print("Not enough capacity!")
    else:
        remaining_capacity -= number_of_students
        print("Registration completed successfully!")
        print("Remaining capacity:", remaining_capacity)

finally:
    print("Registration process finished.")
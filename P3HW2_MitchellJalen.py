# Jalen Mitchell
# December 4, 2026
# P3HW2
# Calculate an employee's regular pay, overtime pay, and gross pay.

# Pseudocode:
# Ask for employee name, hours worked, and hourly pay rate.
# If hours exceed 40, calculate overtime hours and regular hours.
# Otherwise, set overtime hours to zero and use all hours as regular hours.
# Calculate overtime pay, regular pay, and gross pay.
# Display the employee name and all pay information.

name = input('Enter employee\'s name: ')
hours = float(input('Enter number of hours worked: '))
pay_rate = float(input('Enter employee\'s pay rate: '))

if hours > 40:
    overtime = hours - 40
    regular_hours = 40
else:
    overtime = 0
    regular_hours = hours

overtime_pay = overtime * pay_rate * 1.5
regular_pay = regular_hours * pay_rate
gross_pay = regular_pay + overtime_pay

print('-------------------------------------')
print('Employee name:', name)
print()
print(f'{"Hours Worked":<15}{"Pay Rate":<12}{"OverTime":<12}{"OverTime Pay":<16}{"RegHour Pay":<15}{"Gross Pay"}')
print('-' * 80)
print(f'{hours:<15.2f}{pay_rate:<12.2f}{overtime:<12.2f}{overtime_pay:<16.2f}{regular_pay:<15.2f}{gross_pay:.2f}')

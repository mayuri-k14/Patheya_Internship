from Calculator2 import calculate_total, calculate_percentage
from Student import student_details

# Get student details
name, m1, m2, m3 = student_details()

# Calculate total and percentage
total = calculate_total(m1, m2, m3)
percentage = calculate_percentage(total)

# Display result
print("\n----- Student Result -----")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

print("🌷 SGPA Calculator 🌷")

total_credits = 0
total_points = 0
subjects = int(input("How many subjects? "))

for i in range(1, subjects + 1):
    credit = float(input(f"Credits for subject {i}: "))
    grade = float(input(f"Grade point for subject {i} (0-10): "))
    total_credits += credit
    total_points += credit * grade

if total_credits > 0:
    print(f"Your SGPA is {total_points / total_credits:.2f} ✨")
else:
    print("No credits entered.")

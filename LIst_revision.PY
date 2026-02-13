marks = [
    [78, 85, 90],
    [88, 79, 80],
    [95, 89, 92],
    [82, 91, 87]
]


mr = 0
mc = 0


for r, row in enumerate(marks):
    average = sum(marks[r]) / len(marks[r])
    print(average)
    

for c, col in enumerate(marks):
    total_marks = sum(marks[r])
    Highest_total_marks = max(total_marks)
    print(Highest_total_marks)
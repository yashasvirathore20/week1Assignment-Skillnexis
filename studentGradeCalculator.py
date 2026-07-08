def calculateAverage(marks):
    return sum(marks) / len(marks)


def grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "F"



n = int(input("Enter number of subjects: "))
marks = []

for i in range(n):
    m = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(m)

avg = calculateAverage(marks)
grd = grade(avg)

print("Average Marks: ",avg)
print("Grade: ",grd)
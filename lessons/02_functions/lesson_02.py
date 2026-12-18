def grade_exam(score):
    if score>=90:
        return 'Отлично'
    elif score >=70:
        return 'Хорошо'
    elif score>=50:
        return 'Удовлетворительно'
    else:
        return 'Не сдал'

print(grade_exam(95))
print(grade_exam(75))
print(grade_exam(40))
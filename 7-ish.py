def student_result(name, grades):
    if len(grades) == 0:
        return f"Talaba: {name}\nO'rtacha baho: baholar mavjud emas"

    total = 0
    for grade in grades:
        total += grade

    average = total / len(grades)
    return f"Talaba: {name}\nO'rtacha baho: {average}"


print(student_result("Ali", [5, 4, 3]))

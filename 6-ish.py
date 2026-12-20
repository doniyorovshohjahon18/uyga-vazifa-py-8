def get_negative_numbers(numbers):
    negative_numbers = []
    for number in numbers:
        if number < 0:
            negative_numbers.append(number)
    return negative_numbers


print(get_negative_numbers([3, -2, 0, -5]))

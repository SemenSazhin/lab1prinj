def calculate_average(numbers):
    """Функция вычисляет среднее арифметическое списка чисел."""
    
    if len(numbers) == 0:
        return None
    
    total = sum(numbers)
    
    average = total / len(numbers)

    return average


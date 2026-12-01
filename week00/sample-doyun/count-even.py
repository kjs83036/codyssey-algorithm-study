def count_even(numbers: list[int]) -> int:
    """정수 리스트에서 짝수의 개수를 반환한다."""
    even_numbers = []
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
    return len(even_numbers)

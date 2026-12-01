def count_even(numbers: list[int]) -> int:
    """정수 리스트에서 짝수의 개수를 반환한다."""
    return sum(1 for number in numbers if number % 2 == 0)

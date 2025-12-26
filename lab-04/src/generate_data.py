# generate_data.py
import random

def generate_random(n: int) -> list:
    """
    Генерация массива случайных целых чисел.
    Диапазон: от 1 до 10 * n для увеличения разнообразия.
    """
    return [random.randint(1, 10 * n) for _ in range(n)]  # O(n) - создание массива

def generate_sorted(n: int) -> list:
    """
    Генерация уже отсортированного массива.
    Это лучший случай для сортировки вставками и пузырьком (с оптимизацией).
    """
    return list(range(1, n + 1))               # O(n) - создание отсортированного массива

def generate_reversed(n: int) -> list:
    """
    Генерация массива, отсортированного в обратном порядке.
    Это худший случай для сортировки вставками и пузырьком.
    """
    return list(range(n, 0, -1))               # O(n) - создание обратного массива

def generate_almost_sorted(n: int, disorder_percent: int = 5) -> list:
    """
    Генерация почти отсортированного массива.
    Процент беспорядка задается параметром disorder_percent.
    Эффективен для сортировки вставками.
    """
    arr = list(range(1, n + 1))                # O(n) - создание отсортированного массива
    
    # Количество пар для обмена
    swap_count = max(1, n * disorder_percent // 100)  # O(1) - вычисление количества
    
    for _ in range(swap_count):                # O(swap_count) - обмены
        i = random.randint(0, n - 1)           # O(1) - случайный индекс
        j = random.randint(0, n - 1)           # O(1) - случайный индекс
        arr[i], arr[j] = arr[j], arr[i]        # O(1) - обмен элементов
    
    return arr                                  # O(1) - возврат массива

def generate_data_types(n: int) -> dict:
    """
    Генерация всех типов тестовых данных для заданного размера n.
    Возвращает словарь с массивами разных типов.
    """
    return {
        "random": generate_random(n),          # O(n) - случайные данные
        "sorted": generate_sorted(n),          # O(n) - отсортированные данные
        "reversed": generate_reversed(n),      # O(n) - обратно отсортированные
        "almost_sorted": generate_almost_sorted(n, 5)  # O(n) - почти отсортированные
    }
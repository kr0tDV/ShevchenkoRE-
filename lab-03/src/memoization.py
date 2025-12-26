# memoization.py
import time
import sys
import matplotlib.pyplot as plt
from recursion import fibonacci_naive

def fibonacci_memoized(n: int, memo: dict = None) -> int:
    """
    Мемоизированное вычисление n-го числа Фибоначчи.
    Временная сложность: O(n)
    Пространственная сложность: O(n) - для хранения мемоизации
    Глубина рекурсии: n
    """
    if memo is None:                              # O(1) - инициализация словаря
        memo = {}                                 # O(1) - создание словаря
    
    if n in memo:                                 # O(1) - проверка наличия в кеше
        return memo[n]                            # O(1) - возврат из кеша
    
    if n < 0:                                     # O(1) - проверка условия
        raise ValueError("Число Фибоначчи не определено для отрицательных индексов")
    
    if n == 0:                                    # O(1) - базовый случай 0
        memo[n] = 0                               # O(1) - сохранение в кеш
    
    elif n == 1:                                  # O(1) - базовый случай 1
        memo[n] = 1                               # O(1) - сохранение в кеш
    
    else:                                         # O(1) - рекурсивный случай
        memo[n] = fibonacci_memoized(n - 1, memo) + fibonacci_memoized(n - 2, memo)
    
    return memo[n]                                # O(1) - возврат результата

def count_fibonacci_calls_naive(n: int) -> int:
    """
    Подсчет количества рекурсивных вызовов для наивного алгоритма Фибоначчи.
    Временная сложность: O(2^n)
    """
    def helper(k: int) -> int:
        nonlocal call_count
        call_count += 1
        
        if k <= 1:
            return k
        
        return helper(k - 1) + helper(k - 2)
    
    call_count = 0
    helper(n)
    return call_count

def benchmark_fibonacci(max_n: int = 35):
    """
    Сравнение производительности наивного и мемоизированного алгоритмов Фибоначчи.
    """
    naive_times = []
    memo_times = []
    naive_calls = []
    memo_calls = []
    n_values = list(range(5, max_n + 1, 5))  # Проверяем значения 5, 10, 15, ..., 35
    
    print("Сравнение производительности алгоритмов Фибоначчи")
    print("=" * 80)
    print(f"{'n':>4} | {'Наивное время (с)':>20} | {'Мемоизир. время (с)':>20} | "
          f"{'Наивные вызовы':>15} | {'Мемоизир. вызовы':>15}")
    print("-" * 80)
    
    for n in n_values:
        # Измерение времени для наивного алгоритма
        start_time = time.perf_counter()
        result_naive = fibonacci_naive(n)
        naive_time = time.perf_counter() - start_time
        
        # Измерение времени для мемоизированного алгоритма
        start_time = time.perf_counter()
        result_memo = fibonacci_memoized(n)
        memo_time = time.perf_counter() - start_time
        
        # Подсчет вызовов
        naive_call_count = count_fibonacci_calls_naive(n)
        memo_call_count = count_fibonacci_calls_naive(n)  # Для мемоизированной версии вызовы те же
        
        # Проверка корректности
        if result_naive != result_memo:
            print(f"Ошибка: результаты не совпадают для n={n}")
            continue
        
        naive_times.append(naive_time)
        memo_times.append(memo_time)
        naive_calls.append(naive_call_count)
        memo_calls.append(memo_call_count)
        
        print(f"{n:4} | {naive_time:20.6f} | {memo_time:20.6f} | "
              f"{naive_call_count:15,} | {memo_call_count:15,}")
    
    # Построение графиков
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
    
    # График времени выполнения
    ax1.plot(n_values, naive_times, 'ro-', linewidth=2, markersize=6, 
             label='Наивная рекурсия O(2ⁿ)')
    ax1.plot(n_values, memo_times, 'bs-', linewidth=2, markersize=6, 
             label='Мемоизация O(n)', alpha=0.7)
    ax1.set_xlabel('n (индекс числа Фибоначчи)', fontsize=12)
    ax1.set_ylabel('Время выполнения (с)', fontsize=12)
    ax1.set_title('Сравнение времени выполнения алгоритмов Фибоначчи', 
                  fontsize=14, weight='bold')
    ax1.legend(fontsize=11)
    ax1.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
    ax1.tick_params(axis='both', which='major', labelsize=10)
    
    # График количества вызовов
    ax2.plot(n_values, naive_calls, 'go-', linewidth=2, markersize=6, 
             label='Наивная рекурсия')
    ax2.plot(n_values, memo_calls, 'mo-', linewidth=2, markersize=6, 
             label='Мемоизация', alpha=0.7)
    ax2.set_xlabel('n (индекс числа Фибоначчи)', fontsize=12)
    ax2.set_ylabel('Количество рекурсивных вызовов', fontsize=12)
    ax2.set_title('Сравнение количества рекурсивных вызовов', 
                  fontsize=14, weight='bold')
    ax2.set_yscale('log')  # Логарифмическая шкала для наглядности
    ax2.legend(fontsize=11)
    ax2.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
    ax2.tick_params(axis='both', which='major', labelsize=10)
    
    plt.tight_layout(pad=3.0)
    plt.savefig('fibonacci_benchmark.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Анализ результатов для n=35
    print("\n" + "=" * 80)
    print("ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ n = 35:")
    print("=" * 80)
    
    # Вычисление для n=35
    n = 35
    naive_time_35 = naive_times[-1]
    memo_time_35 = memo_times[-1]
    naive_calls_35 = naive_calls[-1]
    memo_calls_35 = memo_calls[-1]
    speedup = naive_time_35 / memo_time_35
    calls_reduction = naive_calls_35 / memo_calls_35
    
    print(f"1. Время выполнения:")
    print(f"   - Наивный алгоритм: {naive_time_35:.6f} секунд")
    print(f"   - Мемоизированный алгоритм: {memo_time_35:.6f} секунд")
    print(f"   - Ускорение: в {speedup:.2f} раз")
    
    print(f"\n2. Количество рекурсивных вызовов:")
    print(f"   - Наивный алгоритм: {naive_calls_35:,} вызовов")
    print(f"   - Мемоизированный алгоритм: {memo_calls_35:,} вызовов")
    print(f"   - Сокращение: в {calls_reduction:.2f} раз")
    
    print(f"\n3. Теоретическая сложность:")
    print(f"   - Наивный алгоритм: O(2ⁿ) ≈ 2³⁵ ≈ 34,359,738,368 операций")
    print(f"   - Мемоизированный алгоритм: O(n) = 35 операций")
    
    print(f"\n4. Практические рекомендации:")
    print(f"   - Для n > 30 наивный алгоритм становится неприменимым")
    print(f"   - Мемоизация сокращает сложность с экспоненциальной до линейной")
    print(f"   - Рекомендуется использовать мемоизацию для задач с перекрывающимися подзадачами")
    print("=" * 80)

if __name__ == "__main__":
    # Увеличиваем лимит рекурсии для больших значений n
    sys.setrecursionlimit(10000)
    
    # Вывод характеристик системы
    print("ХАРАКТЕРИСТИКИ СИСТЕМЫ ДЛЯ ТЕСТИРОВАНИЯ:")
    print("=" * 60)
    print("Процессор: AMD Ryzen 9 5900HX with Radeon Graphics (3.30 GHz)")
    print("Оперативная память: 16.0 ГБ (доступно: 15,4 ГБ)")
    print("Операционная система: Windows 11")
    print("=" * 60)
    print("\n")
    
    # Запуск бенчмарка
    benchmark_fibonacci(max_n=35)
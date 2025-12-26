import time
import random
import matplotlib.pyplot as plt
import numpy as np

def linear_search(arr, target):
    """
    Линейный поиск элемента в массиве.
    Возвращает позицию элемента или -1 при отсутствии.
    """
    for i in range(len(arr)):          # O(n) - перебор всех элементов
        if arr[i] == target:           # O(1) - проверка элемента
            return i                   # O(1) - возврат индекса
    return -1                          # O(1) - элемент не найден
    # Общая сложность: O(n)

def binary_search(arr, target):
    """
    Бинарный поиск в отсортированном массиве.
    Возвращает индекс элемента или -1 при отсутствии.
    """
    left = 0                           # O(1) - левая граница
    right = len(arr) - 1               # O(1) - правая граница
    
    while left <= right:               # O(log n) - логарифмическое деление
        mid = (left + right) // 2      # O(1) - вычисление середины
        if arr[mid] == target:         # O(1) - проверка среднего элемента
            return mid                 # O(1) - элемент найден
        elif arr[mid] < target:        # O(1) - сравнение
            left = mid + 1             # O(1) - сдвиг левой границы
        else:                          # O(1) - сравнение
            right = mid - 1            # O(1) - сдвиг правой границы
    
    return -1                          # O(1) - элемент отсутствует
    # Общая сложность: O(log n)

def generate_sorted_array(length):
    """Генерация отсортированного массива заданной длины."""
    return list(range(length))         # O(n) - создание списка

def measure_time(search_func, arr, target, repetitions=10):
    """
    Измерение среднего времени выполнения алгоритма поиска.
    """
    total_time = 0
    
    for _ in range(repetitions):            # O(repetitions) - повторные запуски
        start_time = time.perf_counter()    # O(1) - начало замера
        search_func(arr, target)            # O(сложность алгоритма)
        end_time = time.perf_counter()      # O(1) - конец замера
        total_time += (end_time - start_time)  # O(1) - суммирование
    
    return total_time / repetitions         # O(1) - усреднение

def compare_search_algorithms():
    """Основная функция для сравнения алгоритмов поиска."""
    # Размеры тестовых массивов
    sizes = [1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000, 500000]
    
    # Типы поиска: первый, последний, средний, отсутствующий элемент
    search_types = ['первый', 'последний', 'средний', 'отсутствующий']
    
    # Словари для хранения результатов
    linear_times = {stype: [] for stype in search_types}
    binary_times = {stype: [] for stype in search_types}
    
    print("Сравнение алгоритмов линейного и бинарного поиска")
    print("=" * 80)
    print("Размер массива | Тип поиска    | Линейный поиск (с) | Бинарный поиск (с)")
    print("-" * 80)
    
    for size in sizes:
        # Генерация отсортированного массива
        test_array = generate_sorted_array(size)
        
        for stype in search_types:
            # Определение целевого элемента в зависимости от типа поиска
            if stype == 'первый':
                target = test_array[0]          # Первый элемент
            elif stype == 'последний':
                target = test_array[-1]         # Последний элемент
            elif stype == 'средний':
                target = test_array[size // 2]  # Средний элемент
            else:  # 'отсутствующий'
                target = -1                     # Отсутствующий элемент
            
            # Измерение времени для линейного поиска
            linear_time = measure_time(linear_search, test_array, target)
            linear_times[stype].append(linear_time)
            
            # Измерение времени для бинарного поиска
            binary_time = measure_time(binary_search, test_array, target)
            binary_times[stype].append(binary_time)
            
            print(f"{size:13} | {stype:12} | {linear_time:.10f} | {binary_time:.10f}")
    
    # Построение графиков
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Цвета для разных типов поиска
    colors = {'первый': 'red', 'последний': 'blue', 'средний': 'green', 'отсутствующий': 'purple'}
    
    # Графики для каждого типа поиска
    for idx, stype in enumerate(search_types):
        ax = axes[idx // 2, idx % 2]
        
        ax.plot(sizes[:len(linear_times[stype])], linear_times[stype], 'o-', color=colors[stype], 
                linewidth=2, markersize=5, label=f'Линейный O(n)')
        ax.plot(sizes[:len(binary_times[stype])], binary_times[stype], 's-', color=colors[stype], 
                linewidth=2, markersize=5, alpha=0.7, label=f'Бинарный O(log n)')
        
        ax.set_xlabel('Размер массива', fontsize=10)
        ax.set_ylabel('Время (с)', fontsize=10)
        ax.set_title(f'Поиск: {stype} элемент', fontsize=12, weight='bold')
        ax.legend(fontsize=9)
        ax.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
        ax.tick_params(axis='both', which='major', labelsize=9)
    
    plt.suptitle('Сравнение производительности алгоритмов поиска', fontsize=16, weight='bold')
    plt.tight_layout(pad=3.0)
    plt.savefig('search_algorithms_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Дополнительный график с логарифмической шкалой (для среднего элемента)
    plt.figure(figsize=(12, 8))
    
    plt.plot(sizes[:len(linear_times['средний'])], linear_times['средний'], 'o-', color='darkorange', 
             linewidth=2.5, markersize=7, label='Линейный поиск O(n)')
    plt.plot(sizes[:len(binary_times['средний'])], binary_times['средний'], 's-', color='royalblue', 
             linewidth=2.5, markersize=7, label='Бинарный поиск O(log n)')
    
    plt.xlabel('Размер массива (элементов)', fontsize=13)
    plt.ylabel('Время выполнения (с)', fontsize=13)
    plt.title('Сравнение алгоритмов поиска\n(логарифмическая шкала по оси Y, средний элемент)', 
              fontsize=15, weight='bold')
    plt.legend(fontsize=12)
    plt.grid(True, linestyle='--', linewidth=0.7, alpha=0.7)
    plt.yscale('log')  # Логарифмическая шкала по оси Y
    plt.tick_params(axis='both', which='major', labelsize=11)
    
    plt.tight_layout()
    plt.savefig('search_algorithms_log_scale.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Анализ результатов
    print("\n" + "=" * 80)
    print("АНАЛИЗ РЕЗУЛЬТАТОВ:")
    print("=" * 80)
    print("1. Линейный поиск демонстрирует сложность O(n):")
    print("   - Время растет пропорционально размеру массива")
    print("   - Худший случай: поиск последнего или отсутствующего элемента")
    print("   - Лучший случай: поиск первого элемента")
    print(f"   - Для массива 500k элементов: {linear_times['последний'][-1]:.6f} сек")
    
    print("\n2. Бинарный поиск демонстрирует сложность O(log n):")
    print("   - Время растет логарифмически от размера массива")
    print("   - Для массива из 500k элементов требуется всего ~19 сравнений")
    print("   - Все случаи (первый, последний, средний, отсутствующий) имеют одинаковую сложность")
    print(f"   - Для массива 500k элементов: {binary_times['средний'][-1]:.10f} сек")
    
    print("\n3. Критический размер данных:")
    print("   - При небольших массивах (<1000) разница в производительности незначительна")
    print("   - При массивах >10000 бинарный поиск значительно эффективнее")
    print("   - Коэффициент ускорения при 500k элементах: ~" + 
          f"{linear_times['средний'][-1]/binary_times['средний'][-1]:.0f} раз")
    
    print("\n4. Влияние типа поиска на линейный алгоритм:")
    print("   - Первый элемент: самый быстрый случай")
    print("   - Средний элемент: среднее время")
    print("   - Последний/отсутствующий: самый медленный случай")
    print("   - Разница может достигать 2 раз для больших массивов")
    
    print("\n5. Практические рекомендации:")
    print("   - Использовать бинарный поиск для отсортированных данных любого размера")
    print("   - Линейный поиск применять только для небольших (<1000) или неотсортированных массивов")
    print("   - Для часто выполняемых операций поиска обязательна предварительная сортировка")
    print("=" * 80)

if __name__ == "__main__":
    # Вывод информации о системе
    print("ХАРАКТЕРИСТИКИ СИСТЕМЫ ДЛЯ ТЕСТИРОВАНИЯ:")
    print("=" * 60)
    print("Процессор: AMD Ryzen 9 5900HX with Radeon Graphics (3.30 GHz)")
    print("Оперативная память: 16.0 ГБ (доступно: 15,4 ГБ)")
    print("Операционная система: Windows 11")
    print("=" * 60)
    print("\n")
    
    # Запуск сравнения алгоритмов
    compare_search_algorithms()
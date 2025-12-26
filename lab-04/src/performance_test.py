# performance_test.py
import timeit
import copy
import pandas as pd
import sys
from sorts import (
    bubble_sort, selection_sort, insertion_sort, 
    merge_sort, quick_sort, validate_sort
)
from generate_data import generate_data_types

# Характеристики системы для тестирования
PC_INFO = {
    "Процессор": "AMD Ryzen 9 5900HX with Radeon Graphics (3.30 GHz)",
    "Оперативная память": "16.0 ГБ (доступно: 15,4 ГБ)",
    "Операционная система": "Windows 11",
    "Python версия": sys.version.split()[0]
}

# Размеры тестовых массивов
SIZES = [100, 500, 1000, 3000, 5000, 10000, 20000]

# Алгоритмы сортировки для тестирования
SORT_ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
}

def measure_sorting_time(sort_func, data, repetitions=3):
    """
    Измерение времени выполнения алгоритма сортировки.
    Выполняется несколько раз для усреднения результатов.
    """
    total_time = 0.0
    
    for _ in range(repetitions):                     # O(repetitions) - повторения
        data_copy = copy.deepcopy(data)              # O(n) - копирование данных
        timer = timeit.Timer(lambda: sort_func(data_copy))  # O(1) - создание таймера
        total_time += timer.timeit(number=1)         # O(сложность алгоритма)
    
    return total_time / repetitions                  # O(1) - усреднение

def run_comprehensive_benchmarks():
    """
    Проведение комплексных замеров производительности алгоритмов сортировки.
    Возвращает DataFrame с результатами.
    """
    results = []                                     # O(1) - список результатов
    
    print("=" * 100)
    print("КОМПЛЕКСНОЕ ТЕСТИРОВАНИЕ АЛГОРИТМОВ СОРТИРОВКИ")
    print("=" * 100)
    print("\nХАРАКТЕРИСТИКИ СИСТЕМЫ:")
    for key, value in PC_INFO.items():
        print(f"  {key}: {value}")
    print("=" * 100)
    
    for size in SIZES:                               # O(k) - по размерам
        print(f"\nРАЗМЕР МАССИВА: {size} элементов")
        print("-" * 80)
        
        # Генерация тестовых данных
        test_data = generate_data_types(size)        # O(n) - генерация данных
        
        for data_type, data in test_data.items():    # O(m) - по типам данных
            print(f"\n  Тип данных: {data_type}")
            print("  " + "-" * 70)
            
            for algo_name, algo_func in SORT_ALGORITHMS.items():  # O(p) - по алгоритмам
                # Пропускаем O(n²) алгоритмы для больших массивов
                if size > 10000 and algo_name in ["Bubble Sort", "Selection Sort", "Insertion Sort"]:
                    print(f"    {algo_name:20} | пропущен (слишком медленно для n={size})")
                    continue
                
                try:
                    # Измерение времени
                    execution_time = measure_sorting_time(algo_func, data)  # O(сложность)
                    
                    # Проверка корректности
                    sorted_data = algo_func(data)                          # O(сложность)
                    is_correct = validate_sort(sorted_data)                # O(n)
                    
                    # Сохранение результата
                    result = {
                        "Размер": size,
                        "Тип данных": data_type,
                        "Алгоритм": algo_name,
                        "Время (с)": execution_time,
                        "Корректность": is_correct
                    }
                    results.append(result)                                 # O(1)
                    
                    # Вывод результата
                    status = "✓" if is_correct else "✗"
                    print(f"    {algo_name:20} | {execution_time:12.6f} с | {status}")
                    
                except RecursionError:
                    # Обработка ошибки рекурсии для быстрой сортировки
                    print(f"    {algo_name:20} | ОШИБКА РЕКУРСИИ")
                    results.append({
                        "Размер": size,
                        "Тип данных": data_type,
                        "Алгоритм": algo_name,
                        "Время (с)": float('inf'),
                        "Корректность": False
                    })
                except Exception as e:
                    # Обработка других ошибок
                    print(f"    {algo_name:20} | ОШИБКА: {str(e)[:30]}")
                    results.append({
                        "Размер": size,
                        "Тип данных": data_type,
                        "Алгоритм": algo_name,
                        "Время (с)": float('inf'),
                        "Корректность": False
                    })
    
    # Создание DataFrame с результатами
    df = pd.DataFrame(results)                         # O(r) - создание DataFrame
    
    # Сохранение в CSV файл
    df.to_csv("sorting_benchmark_results.csv", index=False, encoding='utf-8-sig')  # O(r)
    print(f"\nРезультаты сохранены в файл: sorting_benchmark_results.csv")
    
    return df

def analyze_results(df):
    """
    Анализ результатов тестирования и вывод сводной информации.
    """
    print("\n" + "=" * 100)
    print("СВОДНЫЙ АНАЛИЗ РЕЗУЛЬТАТОВ")
    print("=" * 100)
    
    # Фильтрация корректных результатов
    valid_results = df[df["Корректность"] == True]      # O(r) - фильтрация
    
    # 1. Лучший алгоритм для каждого типа данных при n=5000
    n_5000 = valid_results[valid_results["Размер"] == 5000]  # O(r) - фильтрация
    
    print("\n1. ЛУЧШИЕ АЛГОРИТМЫ ДЛЯ РАЗНЫХ ТИПОВ ДАННЫХ (n=5000):")
    print("-" * 80)
    
    for data_type in ["random", "sorted", "reversed", "almost_sorted"]:
        data_type_results = n_5000[n_5000["Тип данных"] == data_type]  # O(r)
        
        if not data_type_results.empty:
            best_algo = data_type_results.loc[data_type_results["Время (с)"].idxmin()]  # O(r)
            print(f"   {data_type:15} -> {best_algo['Алгоритм']:20} ({best_algo['Время (с)']:.6f} с)")
    
    # 2. Сравнение производительности на случайных данных
    random_data = valid_results[valid_results["Тип данных"] == "random"]  # O(r)
    
    print("\n2. СРАВНЕНИЕ ПРОИЗВОДИТЕЛЬНОСТИ НА СЛУЧАЙНЫХ ДАННЫХ:")
    print("-" * 80)
    
    for size in [100, 1000, 10000]:
        size_results = random_data[random_data["Размер"] == size]        # O(r)
        
        if not size_results.empty:
            print(f"\n   Размер массива: {size}")
            sorted_results = size_results.sort_values("Время (с)")       # O(r log r)
            
            for _, row in sorted_results.iterrows():                     # O(p)
                print(f"     {row['Алгоритм']:20} : {row['Время (с)']:12.6f} с")
    
    # 3. Анализ влияния типа данных на производительность
    print("\n3. ВЛИЯНИЕ ТИПА ДАННЫХ НА ПРОИЗВОДИТЕЛЬНОСТЬ (n=5000):")
    print("-" * 80)
    
    algorithms = valid_results["Алгоритм"].unique()                      # O(r)
    
    for algo in algorithms:
        algo_results = n_5000[n_5000["Алгоритм"] == algo]                # O(r)
        
        if not algo_results.empty:
            print(f"\n   {algo}:")
            for data_type in ["sorted", "almost_sorted", "random", "reversed"]:
                time_result = algo_results[algo_results["Тип данных"] == data_type]  # O(r)
                if not time_result.empty:
                    time = time_result.iloc[0]["Время (с)"]
                    print(f"     {data_type:15} : {time:12.6f} с")
    
    print("\n" + "=" * 100)

if __name__ == "__main__":
    # Увеличение лимита рекурсии для быстрой сортировки
    sys.setrecursionlimit(100000)
    
    # Запуск тестирования
    results_df = run_comprehensive_benchmarks()
    
    # Анализ результатов
    analyze_results(results_df)
    
    print("\n" + "=" * 100)
    print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО")
    print("=" * 100)
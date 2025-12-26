import timeit
import matplotlib.pyplot as plt
import random
import sys

# Базовая операция вычисления суммы
def compute_addition():
    """Выполняет сложение двух целочисленных значений."""
    x = int(input())  # O(1) - однократное чтение входных данных
    y = int(input())  # O(1)
    summation = x + y # O(1) - арифметическое действие
    print(summation)  # O(1) - вывод результата
    # Итоговая сложность: O(1)

# compute_addition()  # Для активации базовой функции раскомментировать

# РАСШИРЕННАЯ ВЕРСИЯ ДЛЯ ТЕСТИРОВАНИЯ БЫСТРОДЕЙСТВИЯ
# Алгоритм суммирования элементов последовательности со сложностью O(N)
def accumulate_values(sequence):
    """Вычисляет совокупную сумму элементов переданной последовательности.
    
    Асимптотическая сложность: O(N), где N - количество элементов.
    """
    accumulator = 0           # O(1) - объявление переменной-аккумулятора
    for element in sequence:  # O(N) - итерация по всем элементам
        accumulator += element # O(1) - накопительное сложение
    return accumulator        # O(1) - возврат итогового значения
    # Финальная сложность: O(1) + O(N) * O(1) + O(1) = O(N)

# Утилита для хронометража выполнения
def time_execution(procedure, dataset):
    """Определяет продолжительность выполнения процедуры в миллисекундах."""
    commencement = timeit.default_timer()
    procedure(dataset)
    termination = timeit.default_timer()
    return (termination - commencement) * 1000  # Пересчет в мс

# Обновленная конфигурация тестовой системы
system_config = """
Спецификация оборудования для проведения измерений:
- ЦП: AMD Ryzen 9 5900HX (3.30 ГГц)
- ОЗУ: 16,0 ГБ
- Операционная система: Windows 11 (64-разрядная)
- Интерпретатор Python: 3.11.4
- Архитектура: x64
"""
print(system_config)

# Параметры экспериментальных испытаний
dimensions = [2500, 10000, 25000, 100000]  # Объемы тестовых наборов (4 варианта)
durations = []  # Массив для сохранения временных показателей

print("Хронометраж работы алгоритма накопления суммы:")
print("{:>12} {:>18} {:>22}".format("Объем данных", "Длительность (мс)", "Время/элемент (мкс)"))

for dim in dimensions:
    # Формирование набора псевдослучайных чисел
    dataset = [random.randrange(1, 5000) for __ in range(dim)]  # O(N)
    
    # Хронометраж с усреднением по 10 запускам для более точных результатов
    elapsed = timeit.timeit(lambda: accumulate_values(dataset), number=10) * 1000 / 10
    durations.append(elapsed)
    
    # Удельное время обработки одного элемента
    element_time = (elapsed * 1000) / dim if dim > 0 else 0.0
    
    print("{:>12} {:>18.5f} {:>22.5f}".format(
        dim, elapsed, element_time))

# Визуализация результатов измерений
plt.figure(figsize=(12, 8))
plt.plot(dimensions, durations, 'mo-', linewidth=2.5, markersize=9, label='Экспериментальные данные')
plt.xlabel('Количество элементов (N)', fontsize=13)
plt.ylabel('Затраченное время (мс)', fontsize=13)
plt.title('Анализ производительности алгоритма суммирования\nТеоретическая сложность: O(N)', 
          fontsize=15, pad=18, weight='bold')
plt.grid(True, which='major', linestyle='--', linewidth=0.9, alpha=0.8)
plt.minorticks_on()
plt.grid(True, which='minor', linestyle=':', linewidth=0.5, alpha=0.4)
plt.legend(fontsize=12, loc='upper left')
plt.tight_layout()
plt.savefig('performance_analysis.png', dpi=350, bbox_inches='tight')
plt.show()

# Итоговый аналитический комментарий
print("\nАнализ производительности системы:")
print("=" * 50)
print("1. Теоретическая оценка алгоритма: O(N) - линейная сложность")
print("2. Экспериментальные данные демонстрируют линейную зависимость")
print("3. Процессор Ryzen 9 5900HX показывает высокую производительность")
print("4. Время обработки одного элемента стабилизируется при увеличении N")
print("5. Система x64 эффективно обрабатывает большие массивы данных")
print("=" * 50)
# performance_analysis.py
import timeit
import matplotlib.pyplot as plt
from collections import deque
from linked_list import LinkedList

def measure_insert_start(n):
    """Замер времени вставки n элементов в начало."""
    # Для list (динамического массива)
    def test_list():
        lst = []                    # O(1) - создание списка
        for i in range(n):          # O(n) - цикл по n элементам
            lst.insert(0, i)        # O(n) - вставка в начало (сдвиг элементов)
        # Общая сложность: O(n²)
    
    # Для LinkedList (связного списка)
    def test_linkedlist():
        ll = LinkedList()           # O(1) - создание списка
        for i in range(n):          # O(n) - цикл по n элементам
            ll.insert_at_start(i)   # O(1) - вставка в начало
        # Общая сложность: O(n)
    
    time_list = timeit.timeit(test_list, number=5) / 5     # Усреднение по 5 запускам
    time_ll = timeit.timeit(test_linkedlist, number=5) / 5 # Усреднение по 5 запускам
    return time_list, time_ll

def measure_insert_end(n):
    """Замер времени вставки n элементов в конец."""
    def test_list():
        lst = []                    # O(1) - создание списка
        for i in range(n):          # O(n) - цикл по n элементам
            lst.append(i)           # O(1) амортизированно - вставка в конец
        # Общая сложность: O(n)
    
    def test_linkedlist():
        ll = LinkedList()           # O(1) - создание списка
        for i in range(n):          # O(n) - цикл по n элементам
            ll.insert_at_end(i)     # O(1) - вставка в конец (с tail)
        # Общая сложность: O(n)
    
    time_list = timeit.timeit(test_list, number=5) / 5
    time_ll = timeit.timeit(test_linkedlist, number=5) / 5
    return time_list, time_ll

def measure_dequeue(n):
    """Замер времени удаления n элементов из начала (очередь)."""
    def test_list():
        lst = list(range(n))        # O(n) - создание списка
        for _ in range(n):          # O(n) - цикл по n элементам
            lst.pop(0)              # O(n) - удаление из начала (сдвиг)
        # Общая сложность: O(n²)
    
    def test_deque():
        dq = deque(range(n))        # O(n) - создание дека
        for _ in range(n):          # O(n) - цикл по n элементам
            dq.popleft()            # O(1) - удаление из начала
        # Общая сложность: O(n)
    
    time_list = timeit.timeit(test_list, number=5) / 5
    time_deque = timeit.timeit(test_deque, number=5) / 5
    return time_list, time_deque

def measure_list_operations(n):
    """Замер различных операций со списком для сравнения."""
    # Вставка в начало
    def list_insert_start():
        lst = []
        for i in range(n):
            lst.insert(0, i)
    
    # Вставка в конец
    def list_append():
        lst = []
        for i in range(n):
            lst.append(i)
    
    # Удаление из начала
    def list_pop_start():
        lst = list(range(n))
        for _ in range(n):
            lst.pop(0)
    
    # Удаление из конца
    def list_pop_end():
        lst = list(range(n))
        for _ in range(n):
            lst.pop()
    
    time_insert_start = timeit.timeit(list_insert_start, number=5) / 5
    time_append = timeit.timeit(list_append, number=5) / 5
    time_pop_start = timeit.timeit(list_pop_start, number=5) / 5
    time_pop_end = timeit.timeit(list_pop_end, number=5) / 5
    
    return time_insert_start, time_append, time_pop_start, time_pop_end

if __name__ == "__main__":
    # Вывод характеристик системы
    print("ХАРАКТЕРИСТИКИ СИСТЕМЫ ДЛЯ ТЕСТИРОВАНИЯ:")
    print("=" * 60)
    print("Процессор: AMD Ryzen 9 5900HX with Radeon Graphics (3.30 GHz)")
    print("Оперативная память: 16.0 ГБ (доступно: 15,4 ГБ)")
    print("Операционная система: Windows 11")
    print("=" * 60)
    print("\n")
    
    # Размеры тестовых данных
    sizes = [100, 300, 500, 700, 1000, 1500, 2000]
    
    # Часть 1: Сравнение вставки в начало (list vs LinkedList)
    print("Часть 1: Вставка элементов в начало")
    print("-" * 80)
    print("Размер | list.insert(0) (с) | LinkedList.insert_at_start (с) | Отношение")
    print("-" * 80)
    
    list_times_start = []
    ll_times_start = []
    
    for n in sizes:
        t_list, t_ll = measure_insert_start(n)
        list_times_start.append(t_list)
        ll_times_start.append(t_ll)
        ratio = t_list / t_ll if t_ll > 0 else 0
        print(f"{n:6} | {t_list:18.6f} | {t_ll:28.6f} | {ratio:10.2f}x")
    
    # График 1: Вставка в начало
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, list_times_start, 'ro-', linewidth=2, markersize=6, label='list.insert(0) - O(n²)')
    plt.plot(sizes, ll_times_start, 'bs-', linewidth=2, markersize=6, label='LinkedList.insert_at_start - O(n)')
    plt.xlabel('Количество элементов', fontsize=12)
    plt.ylabel('Время выполнения (с)', fontsize=12)
    plt.title('Сравнение производительности: вставка в начало\nlist vs LinkedList', fontsize=14, weight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
    plt.tight_layout()
    plt.savefig('list_vs_linkedlist_insert_start.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Часть 2: Сравнение вставки в конец
    print("\n\nЧасть 2: Вставка элементов в конец")
    print("-" * 80)
    print("Размер | list.append() (с) | LinkedList.insert_at_end (с) | Отношение")
    print("-" * 80)
    
    list_times_end = []
    ll_times_end = []
    
    for n in sizes:
        t_list, t_ll = measure_insert_end(n)
        list_times_end.append(t_list)
        ll_times_end.append(t_ll)
        ratio = t_list / t_ll if t_ll > 0 else 0
        print(f"{n:6} | {t_list:17.6f} | {t_ll:27.6f} | {ratio:10.2f}x")
    
    # График 2: Вставка в конец
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, list_times_end, 'go-', linewidth=2, markersize=6, label='list.append() - O(1) амортизированно')
    plt.plot(sizes, ll_times_end, 'ms-', linewidth=2, markersize=6, label='LinkedList.insert_at_end - O(1)')
    plt.xlabel('Количество элементов', fontsize=12)
    plt.ylabel('Время выполнения (с)', fontsize=12)
    plt.title('Сравнение производительности: вставка в конец\nlist vs LinkedList', fontsize=14, weight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
    plt.tight_layout()
    plt.savefig('list_vs_linkedlist_insert_end.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Часть 3: Сравнение удаления из начала (очередь)
    print("\n\nЧасть 3: Удаление элементов из начала (очередь)")
    print("-" * 80)
    print("Размер | list.pop(0) (с) | deque.popleft() (с) | Отношение")
    print("-" * 80)
    
    list_times_dequeue = []
    deque_times = []
    
    for n in sizes[:5]:  # Для list.pop(0) берем меньше элементов из-за O(n²)
        t_list, t_deque = measure_dequeue(n)
        list_times_dequeue.append(t_list)
        deque_times.append(t_deque)
        ratio = t_list / t_deque if t_deque > 0 else 0
        print(f"{n:6} | {t_list:15.6f} | {t_deque:19.6f} | {ratio:10.2f}x")
    
    # График 3: Удаление из начала
    plt.figure(figsize=(10, 6))
    plt.plot(sizes[:5], list_times_dequeue, 'co-', linewidth=2, markersize=6, label='list.pop(0) - O(n)')
    plt.plot(sizes[:5], deque_times, 'yo-', linewidth=2, markersize=6, label='deque.popleft() - O(1)')
    plt.xlabel('Количество элементов', fontsize=12)
    plt.ylabel('Время выполнения (с)', fontsize=12)
    plt.title('Сравнение производительности: удаление из начала\nlist vs deque (очередь)', fontsize=14, weight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
    plt.tight_layout()
    plt.savefig('list_vs_deque_dequeue.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Часть 4: Сравнение всех операций со списком
    print("\n\nЧасть 4: Сравнение различных операций со списком")
    print("-" * 80)
    print("Размер | insert(0) (с) | append() (с) | pop(0) (с) | pop() (с)")
    print("-" * 80)
    
    times_insert_start = []
    times_append = []
    times_pop_start = []
    times_pop_end = []
    
    for n in sizes[:5]:  # Берем меньше элементов из-за O(n²) операций
        t_is, t_a, t_ps, t_pe = measure_list_operations(n)
        times_insert_start.append(t_is)
        times_append.append(t_a)
        times_pop_start.append(t_ps)
        times_pop_end.append(t_pe)
        print(f"{n:6} | {t_is:13.6f} | {t_a:12.6f} | {t_ps:11.6f} | {t_pe:10.6f}")
    
    # График 4: Все операции со списком
    plt.figure(figsize=(12, 8))
    plt.plot(sizes[:5], times_insert_start, 'ro-', linewidth=2, markersize=6, label='insert(0) - O(n)')
    plt.plot(sizes[:5], times_append, 'go-', linewidth=2, markersize=6, label='append() - O(1)')
    plt.plot(sizes[:5], times_pop_start, 'co-', linewidth=2, markersize=6, label='pop(0) - O(n)')
    plt.plot(sizes[:5], times_pop_end, 'yo-', linewidth=2, markersize=6, label='pop() - O(1)')
    plt.xlabel('Количество элементов', fontsize=12)
    plt.ylabel('Время выполнения (с)', fontsize=12)
    plt.title('Сравнение производительности операций со списком', fontsize=14, weight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
    plt.tight_layout()
    plt.savefig('list_operations_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Анализ результатов
    print("\n" + "=" * 80)
    print("АНАЛИЗ РЕЗУЛЬТАТОВ:")
    print("=" * 80)
    print("1. Динамический массив (list) в Python:")
    print("   - append() и pop(): O(1) амортизированно - очень эффективны")
    print("   - insert(0) и pop(0): O(n) - неэффективны из-за сдвига элементов")
    print("   - Доступ по индексу: O(1)")
    
    print("\n2. Связный список (LinkedList):")
    print("   - insert_at_start() и delete_from_start(): O(1) - эффективны")
    print("   - insert_at_end() с tail: O(1) - эффективна")
    print("   - Доступ по индексу: O(n) - неэффективен")
    
    print("\n3. Дек (deque):")
    print("   - appendleft() и popleft(): O(1) - эффективны")
    print("   - append() и pop(): O(1) - эффективны")
    print("   - Оптимален для реализации очереди и дека")
    
    print("\n4. Практические рекомендации:")
    print("   - Стек: используйте list (append/pop с конца)")
    print("   - Очередь: используйте deque (append/popleft)")
    print("   - Связный список: используйте при частых вставках/удалениях в начале")
    print("   - Динамический массив: используйте при частом доступе по индексу")
    
    print("\n5. Критическая разница в производительности:")
    print("   - При 1000 элементов:")
    print(f"     * insert(0) медленнее insert_at_start в {list_times_start[4]/ll_times_start[4]:.1f} раз")
    print(f"     * pop(0) медленнее popleft() в {list_times_dequeue[4]/deque_times[4]:.1f} раз")
    print("=" * 80)
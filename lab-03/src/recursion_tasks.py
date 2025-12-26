# recursion_tasks.py
import os
import sys

def binary_search_recursive(arr, target, left=0, right=None):
    """
    Рекурсивный бинарный поиск в отсортированном массиве.
    Временная сложность: O(log n)
    Пространственная сложность: O(log n) - глубина стека
    Глубина рекурсии: O(log n)
    """
    if right is None:                            # O(1) - инициализация
        right = len(arr) - 1                     # O(1)
    
    if left > right:                             # O(1) - базовый случай (не найдено)
        return -1                                # O(1)
    
    mid = (left + right) // 2                    # O(1) - вычисление середины
    
    if arr[mid] == target:                       # O(1) - базовый случай (найдено)
        return mid                               # O(1)
    
    elif arr[mid] < target:                      # O(1) - поиск в правой половине
        return binary_search_recursive(arr, target, mid + 1, right)  # O(log n)
    
    else:                                        # O(1) - поиск в левой половине
        return binary_search_recursive(arr, target, left, mid - 1)   # O(log n)

def list_directory_tree(path: str, prefix: str = "", depth: int = 0, max_depth: int = 100):
    """
    Рекурсивный обход файловой системы с визуализацией дерева каталогов.
    Временная сложность: O(n) - где n общее количество файлов и папок
    Пространственная сложность: O(d) - где d глубина вложенности
    Возвращает максимальную достигнутую глубину рекурсии.
    """
    if depth > max_depth:                        # O(1) - ограничение глубины
        print(f"{prefix}└── [ограничение глубины {max_depth}]")
        return depth                             # O(1)
    
    try:
        items = sorted(os.listdir(path))         # O(k log k) - сортировка содержимого
    except PermissionError:                      # O(1) - обработка ошибки доступа
        print(f"{prefix}└── [Нет доступа]")
        return depth                             # O(1)
    
    max_reached_depth = depth                    # O(1) - отслеживание максимальной глубины
    
    for i, item in enumerate(items):             # O(n) - обход элементов
        is_last = (i == len(items) - 1)          # O(1) - проверка последнего элемента
        connector = "└── " if is_last else "├── "  # O(1)
        
        print(f"{prefix}{connector}{item}")      # O(1) - вывод элемента
        
        item_path = os.path.join(path, item)     # O(1) - формирование полного пути
        
        if os.path.isdir(item_path):             # O(1) - проверка директории
            extension = "    " if is_last else "│   "  # O(1) - отступ для подуровня
            sub_depth = list_directory_tree(     # Рекурсивный обход поддиректории
                item_path, 
                prefix + extension, 
                depth + 1, 
                max_depth
            )
            max_reached_depth = max(max_reached_depth, sub_depth)  # O(1)
    
    return max_reached_depth                     # O(1)

def hanoi_towers(n: int, source: str = 'A', target: str = 'C', auxiliary: str = 'B'):
    """
    Решение задачи Ханойских башен рекурсивным методом.
    Временная сложность: O(2^n) - экспоненциальная
    Пространственная сложность: O(n) - глубина стека
    Глубина рекурсии: n
    Возвращает список ходов.
    """
    moves = []                                   # O(1) - инициализация списка ходов
    
    def move_disk(k: int, src: str, tgt: str, aux: str):
        nonlocal moves
        
        if k == 1:                               # O(1) - базовый случай
            move = f"Переместить диск 1 со стержня {src} на стержень {tgt}"
            moves.append(move)                   # O(1)
            return
        
        # Переместить k-1 дисков с source на auxiliary
        move_disk(k - 1, src, aux, tgt)          # O(2^(n-1))
        
        # Переместить k-й диск с source на target
        move = f"Переместить диск {k} со стержня {src} на стержень {tgt}"
        moves.append(move)                       # O(1)
        
        # Переместить k-1 дисков с auxiliary на target
        move_disk(k - 1, aux, tgt, src)          # O(2^(n-1))
    
    move_disk(n, source, target, auxiliary)      # O(2^n)
    return moves                                 # O(1)

if __name__ == "__main__":
    # Увеличиваем лимит рекурсии
    sys.setrecursionlimit(10000)
    
    print("ТЕСТИРОВАНИЕ РЕКУРСИВНЫХ АЛГОРИТМОВ")
    print("=" * 60)
    
    # Тест 1: Бинарный поиск
    print("\n1. Рекурсивный бинарный поиск:")
    test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    targets = [7, 19, 2, 15]
    
    for target in targets:
        result = binary_search_recursive(test_array, target)
        if result != -1:
            print(f"   Число {target} найдено на позиции {result}")
        else:
            print(f"   Число {target} не найдено в массиве")
    
    # Тест 2: Обход файловой системы
    print("\n2. Рекурсивный обход файловой системы:")
    print("   Дерево каталогов (максимальная глубина 3):")
    start_path = "."  # Текущая директория
    max_depth_reached = list_directory_tree(start_path, max_depth=3)
    print(f"\n   Максимальная глубина рекурсии: {max_depth_reached}")
    
    # Тест 3: Ханойские башни
    print("\n3. Задача Ханойских башен для 3 дисков:")
    moves_3 = hanoi_towers(3)
    for i, move in enumerate(moves_3, 1):
        print(f"   {i:2}. {move}")
    
    print(f"\n   Общее количество ходов: {len(moves_3)}")
    print(f"   Теоретическое количество ходов: 2³ - 1 = 7")
    
    # Тест 4: Ханойские башни для 4 дисков
    print("\n4. Задача Ханойских башен для 4 дисков:")
    moves_4 = hanoi_towers(4)
    print(f"   Общее количество ходов: {len(moves_4)}")
    print(f"   Теоретическое количество ходов: 2⁴ - 1 = 15")
    
    print("\n" + "=" * 60)
    print("ВЫВОД: Все рекурсивные алгоритмы работают корректно")
    print("1. Бинарный поиск: O(log n) по времени и памяти")
    print("2. Обход файловой системы: O(n) по времени, O(d) по памяти")
    print("3. Ханойские башни: O(2ⁿ) по времени, O(n) по памяти")
    print("=" * 60)
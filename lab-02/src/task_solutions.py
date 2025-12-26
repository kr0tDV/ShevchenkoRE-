# task_solutions.py
from collections import deque

def is_balanced_brackets(s: str) -> bool:
    """
    Проверка сбалансированности скобок с использованием стека.
    Сложность: O(n) по времени, O(n) по памяти.
    """
    stack = []                           # O(1) - создание стека (list)
    pairs = {')': '(', ']': '[', '}': '{'}  # O(1) - создание словаря
    
    for char in s:                       # O(n) - обход всех символов
        if char in '([{':                # O(1) - проверка на открывающую скобку
            stack.append(char)           # O(1) - добавление в стек
        elif char in ')]}':              # O(1) - проверка на закрывающую скобку
            if not stack:                # O(1) - проверка пустоты стека
                return False             # O(1) - возврат false
            if stack.pop() != pairs[char]:  # O(1) - извлечение и сравнение
                return False             # O(1) - возврат false
    
    return not stack                     # O(1) - проверка пустоты стека

def simulate_print_queue(jobs):
    """
    Симуляция обработки задач в очереди печати.
    Сложность: O(n) по времени, O(n) по памяти.
    """
    queue = deque(jobs)                  # O(n) - создание очереди из списка
    processed = []                       # O(1) - создание списка результатов
    
    while queue:                         # O(n) - пока очередь не пуста
        job = queue.popleft()            # O(1) - извлечение задачи из начала
        processed.append(f"Обработано: {job}")  # O(1) - добавление в результаты
    
    return processed                     # O(1) - возврат результатов

def is_palindrome(s: str) -> bool:
    """
    Проверка, является ли строка палиндромом с использованием дека.
    Сложность: O(n) по времени, O(n) по памяти.
    """
    # Оставляем только буквы и цифры, приводим к нижнему регистру
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())  # O(n)
    
    dq = deque(cleaned)                  # O(n) - создание дека из строки
    
    while len(dq) > 1:                   # O(n) - пока в деке больше 1 элемента
        if dq.popleft() != dq.pop():     # O(1) - сравнение первого и последнего
            return False                 # O(1) - возврат false
    
    return True                          # O(1) - возврат true

# Примеры использования и тестирования
if __name__ == "__main__":
    print("ТЕСТИРОВАНИЕ ПРАКТИЧЕСКИХ ЗАДАЧ:")
    print("=" * 60)
    
    # Задача 1: Проверка сбалансированности скобок
    print("\n1. Проверка сбалансированности скобок:")
    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([{}])", True),
        ("([)]", False),
        ("{[()]}", True),
    ]
    
    for test_str, expected in test_cases:
        result = is_balanced_brackets(test_str)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{test_str}' -> {result} (ожидалось: {expected})")
    
    # Задача 2: Очередь печати
    print("\n2. Симуляция очереди печати:")
    print_jobs = ["документ1.pdf", "отчет.docx", "презентация.pptx", "изображение.jpg"]
    processed = simulate_print_queue(print_jobs)
    for i, job in enumerate(processed, 1):
        print(f"  {i}. {job}")
    
    # Задача 3: Проверка палиндрома
    print("\n3. Проверка строк на палиндром:")
    palindrome_tests = [
        ("А роза упала на лапу Азора", True),
        ("racecar", True),
        ("level", True),
        ("hello", False),
        ("A man a plan a canal Panama", True),
        ("Не ворона", False),
    ]
    
    for test_str, expected in palindrome_tests:
        result = is_palindrome(test_str)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{test_str[:20]}...' -> {result} (ожидалось: {expected})")
    
    print("\n" + "=" * 60)
    print("ВЫВОД: Все задачи решены с использованием оптимальных структур данных")
    print("- Скобки: стек (list)")
    print("- Очередь печати: очередь (deque)")
    print("- Палиндром: дек (deque)")
    print("=" * 60)
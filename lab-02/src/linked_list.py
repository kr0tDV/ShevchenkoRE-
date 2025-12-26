# linked_list.py
class Node:
    """Узел связного списка. O(1) - создание узла."""
    def __init__(self, data):
        self.data = data  # O(1) - присваивание значения
        self.next = None  # O(1) - инициализация ссылки

class LinkedList:
    """Односвязный список с указателем на хвост."""
    def __init__(self):
        self.head = None  # O(1) - инициализация головы
        self.tail = None  # O(1) - инициализация хвоста
    
    def insert_at_start(self, data):
        """Вставка элемента в начало списка. Сложность: O(1)."""
        new_node = Node(data)          # O(1) - создание узла
        if not self.head:              # O(1) - проверка на пустоту
            self.head = new_node       # O(1) - установка головы
            self.tail = new_node       # O(1) - установка хвоста
        else:
            new_node.next = self.head  # O(1) - связывание нового узла
            self.head = new_node       # O(1) - обновление головы
    
    def insert_at_end(self, data):
        """Вставка элемента в конец списка. Сложность: O(1)."""
        new_node = Node(data)          # O(1) - создание узла
        if not self.tail:              # O(1) - проверка на пустоту
            self.head = new_node       # O(1) - установка головы
            self.tail = new_node       # O(1) - установка хвоста
        else:
            self.tail.next = new_node  # O(1) - связывание с хвостом
            self.tail = new_node       # O(1) - обновление хвоста
    
    def delete_from_start(self):
        """Удаление элемента из начала списка. Сложность: O(1)."""
        if not self.head:              # O(1) - проверка на пустоту
            raise IndexError("Список пуст")
        data = self.head.data          # O(1) - сохранение данных
        if self.head == self.tail:     # O(1) - проверка на один элемент
            self.head = None           # O(1) - обнуление головы
            self.tail = None           # O(1) - обнуление хвоста
        else:
            self.head = self.head.next # O(1) - перемещение головы
        return data                    # O(1) - возврат данных
    
    def traversal(self):
        """Обход всех элементов списка. Сложность: O(n)."""
        result = []                    # O(1) - создание списка
        current = self.head            # O(1) - установка текущего узла
        while current:                 # O(n) - цикл по всем элементам
            result.append(current.data)# O(1) - добавление элемента
            current = current.next     # O(1) - переход к следующему
        return result                  # O(1) - возврат результата
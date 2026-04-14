class QueueTwoStacks:
    def __init__(self):
        self.stack_in = []   
        self.stack_out = [] 

    def enqueue(self, item):
        """Добавить элемент в очередь"""
        self.stack_in.append(item)

    def dequeue(self):
        """Извлечь элемент из очереди"""
        self._transfer()
        if self.stack_out:
            return self.stack_out.pop()
        raise IndexError("dequeue from empty queue")

    def peek(self):
        """Посмотреть первый элемент без извлечения"""
        self._transfer()
        if self.stack_out:
            return self.stack_out[-1]
        raise IndexError("peek from empty queue")

    def _transfer(self):
        """
        Переносит элементы из stack_in в stack_out,
        если stack_out пуст и нужно извлечь элемент.
        """
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())

    def is_empty(self):
        return not self.stack_in and not self.stack_out

    def size(self):
        return len(self.stack_in) + len(self.stack_out)
    
def main():
    queue = QueueTwoStacks()
    
    # Пустая очередь
    print(f"Очередь пуста: {queue.is_empty()}")
    print(f"Размер очереди: {queue.size()}")
    
    # Добавление элементов
    test_items = [1, 2, 3, "hello", "world", 42]
    for item in test_items:
        queue.enqueue(item)
        print(f"Добавлен: {item}")
    
    print(f"Размер очереди: {queue.size()}")
    print(f"Очередь пуста: {queue.is_empty()}")
    
    # Просмотр первого элемента
    first = queue.peek()
    print(f"Первый элемент: {first}")
    print(f"Размер очереди после peек: {queue.size()}")
    
    # Извлечение элементов
    extracted = []
    for i in range(3):
        item = queue.dequeue()
        extracted.append(item)
        print(f"Извлечен: {item}")
    
    print(f"Извлечено: {extracted}")
    print(f"Осталось в очереди: {queue.size()}")
    
if __name__ == "__main__":
    main()
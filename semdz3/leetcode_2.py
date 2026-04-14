class MyCircularQueue:
    def __init__(self, k: int):
        self.queue = [0] * k  
        self.size = k
        self.front = 0        # указатель на первый элемент
        self.rear = -1        # указатель на последний элемент
        self.count = 0        # текущее количество элементов

    def enQueue(self, value: int) -> bool:
        """
        Добавляет элемент в конец очереди.
        Возвращает True, если операция успешна.
        """
        if self.isFull():
            return False
        
        # Перемещаем rear по кругу и добавляем элемент
        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = value
        self.count += 1
        return True

    def deQueue(self) -> bool:
        """
        Удаляет элемент из начала очереди.
        Возвращает True, если операция успешна.
        """
        if self.isEmpty():
            return False
        
        # Перемещаем front по кругу
        self.front = (self.front + 1) % self.size
        self.count -= 1
        return True

    def Front(self) -> int:
        """
        Возвращает первый элемент очереди.
        Если очередь пуста, возвращает -1.
        """
        if self.isEmpty():
            return -1
        return self.queue[self.front]

    def Rear(self) -> int:
        """
        Возвращает последний элемент очереди.
        Если очередь пуста, возвращает -1.
        """
        if self.isEmpty():
            return -1
        return self.queue[self.rear]

    def isEmpty(self) -> bool:
        """
        Проверяет, пуста ли очередь.
        """
        return self.count == 0

    def isFull(self) -> bool:
        """
        Проверяет, заполнена ли очередь.
        """
        return self.count == self.size

if __name__ == "__main__":
    circularQueue = MyCircularQueue(3)  
    print(circularQueue.enQueue(1))   
    print(circularQueue.enQueue(2))   
    print(circularQueue.enQueue(3))   
    print(circularQueue.enQueue(4))   
    print(circularQueue.Rear())         
    print(circularQueue.isFull())       
    print(circularQueue.deQueue())     
    print(circularQueue.enQueue(4))     
    print(circularQueue.Rear())         
    print(circularQueue.Front())        
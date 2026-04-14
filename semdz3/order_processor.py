import heapq
from dataclasses import dataclass
from enum import IntEnum
from typing import Optional
import time

class Priority(IntEnum):
    VIP = 1
    HIGH = 2
    NORMAL = 3
    LOW = 4

@dataclass(order=True)
class Order:
    priority: int
    timestamp: float
    order_id: int
    table_number: int
    items: list
    
    def __init__(self, order_id: int, table: int, items: list, priority: Priority):
        self.priority = priority.value
        self.timestamp = time.time()
        self.order_id = order_id
        self.table_number = table
        self.items = items

class RestaurantOrderSystem:
    def __init__(self):
        self.order_queue = []
        self.order_counter = 0
        self.completed_orders = []
        
    def add_order(self, table: int, items: list, priority: Priority = Priority.NORMAL) -> int:
        """Добавить заказ в очередь"""
        self.order_counter += 1
        order = Order(self.order_counter, table, items, priority)
        heapq.heappush(self.order_queue, order)
        print(f"Заказ #{order.order_id} добавлен. Стол: {table}, Приоритет: {priority.name}")
        return order.order_id
    
    def get_next_order(self) -> Optional[Order]:
        """Получить следующий заказ для приготовления"""
        if self.order_queue:
            order = heapq.heappop(self.order_queue)
            self.completed_orders.append(order)
            return order
        return None
    
    def peek_next(self) -> Optional[Order]:
        """Посмотреть следующий заказ без удаления"""
        if self.order_queue:
            return self.order_queue[0]
        return None
    
    def cancel_order(self, order_id: int) -> bool:
        """Отменить заказ по ID"""
        for i, order in enumerate(self.order_queue):
            if order.order_id == order_id:
                self.order_queue.pop(i)
                heapq.heapify(self.order_queue)
                return True
        return False
    
    def queue_size(self) -> int:
        return len(self.order_queue)
    
    def get_queue_info(self) -> list:
        """Получить информацию о всех заказах в очереди"""
        return [(order.order_id, order.table_number, Priority(order.priority).name, order.items) 
                for order in sorted(self.order_queue)]
        
def main():
    """Проверка работы системы заказов"""
    print("=" * 50)
    print("ТЕСТИРОВАНИЕ СИСТЕМЫ ЗАКАЗОВ РЕСТОРАНА")
    print("=" * 50)
    
    restaurant = RestaurantOrderSystem()
    
    # Добавление заказов с разными приоритетами
    print("\nДобавление заказов")
    print("-" * 30)
    
    id1 = restaurant.add_order(1, ["Стейк", "Салат"], Priority.NORMAL)
    id2 = restaurant.add_order(2, ["Суп", "Чай"], Priority.HIGH)
    id3 = restaurant.add_order(3, ["Десерт"], Priority.VIP)
    id4 = restaurant.add_order(4, ["Пицца", "Кола"], Priority.LOW)
    id5 = restaurant.add_order(5, ["Паста", "Вино"], Priority.NORMAL)
    
    # Проверка размера очереди
    print(f"\nРазмер очереди")
    print("-" * 30)
    print(f"Заказов в очереди: {restaurant.queue_size()}")
    
    # Просмотр следующего заказа
    print(f"\nПросмотр следующего заказа")
    print("-" * 30)
    next_order = restaurant.peek_next()
    if next_order:
        print(f"Следующий заказ: #{next_order.order_id} (Стол {next_order.table_number}, Приоритет: {Priority(next_order.priority).name})")
    
    # Информация о всей очереди
    print(f"\nСостояние очереди")
    print("-" * 30)
    queue_info = restaurant.get_queue_info()
    print("Очередь заказов:")
    for order_id, table, priority, items in queue_info:
        print(f"  #{order_id} | Стол {table} | {priority} | {', '.join(items)}")
        
    # Отмена заказа
    print(f"\nОтмена заказа")
    print("-" * 30)
    cancelled = restaurant.cancel_order(id2)
    print(f"Отмена заказа #{id2}: {'успешно' if cancelled else 'не найден'}")
    print(f"Заказов после отмены: {restaurant.queue_size()}")
    
    # Попытка отменить несуществующий заказ
    cancelled_fake = restaurant.cancel_order(999)
    assert cancelled_fake == False, "Несуществующий заказ не должен быть отменен"
    
    # Обработка заказов
    print(f"\nОбработка заказов")
    print("-" * 30)
    
    while restaurant.queue_size() > 0:
        order = restaurant.get_next_order()
        if order:
            print(f"Обработан заказ #{order.order_id} (Стол {order.table_number}, Приоритет: {Priority(order.priority).name})")
    
    # Пустая очередь
    print(f"\nПустая очередь")
    print("-" * 30)
    
    empty_order = restaurant.get_next_order()
    assert empty_order is None, "Из пустой очереди должен возвращаться None"
    print("get_next_order() возвращает None для пустой очереди")
    
    empty_peek = restaurant.peek_next()
    assert empty_peek is None, "peek_next() должен возвращать None для пустой очереди"
    print("peek_next() возвращает None для пустой очереди")
    
    assert restaurant.queue_size() == 0, "Размер пустой очереди должен быть 0"
    print("queue_size() возвращает 0 для пустой очереди")
    
    # Проверка completed_orders
    print(f"\nИстория выполненных заказов")
    print("-" * 30)
    print(f"Всего выполнено заказов: {len(restaurant.completed_orders)}")
    for order in restaurant.completed_orders:
        print(f"  #{order.order_id} | Стол {order.table_number} | {', '.join(order.items)}")

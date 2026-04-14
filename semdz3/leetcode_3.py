from collections import deque

class RecentCounter:
    def __init__(self):
        self.requests = deque()

    def ping(self, t: int) -> int:
        """
        Добавляет новый запрос в момент времени t и возвращает
        количество запросов за последние 3000 мс.
        """
        self.requests.append(t)
        
        # Удаляем все запросы, которые старше t - 3000
        while self.requests and self.requests[0] < t - 3000:
            self.requests.popleft()
        
        return len(self.requests)

if __name__ == "__main__":
    recentCounter = RecentCounter()
    print(recentCounter.ping(1))     #
    print(recentCounter.ping(100))   
    print(recentCounter.ping(3001)) 
    print(recentCounter.ping(3002))  
    print(recentCounter.ping(6000))  
import heapq

class EventManager:
    def __init__(self, events: List[List[int]]):
        self.h=[]
        self.d={}
        for i,p in events:
            self.d[i]=p
            heapq.heappush(self.h,(-p,i))

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        self.d[eventId]=newPriority
        heapq.heappush(self.h,(-newPriority,eventId))

    def pollHighest(self) -> int:
        while self.h:
            p,i=heapq.heappop(self.h)
            if self.d.get(i)==-p:
                del self.d[i]
                return i
        return -1
class Solution:
    def wateringPlants(self, plants: List[int], capacity: int) -> int:
        s = 0
        c = capacity
        for i, p in enumerate(plants):
            if c >= p:
                c -= p
                s += 1
            else:
                c = capacity
                s += 2 * i + 1
                c -= p
        return s

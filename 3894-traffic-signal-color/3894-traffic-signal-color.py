class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif 30 < timer <= 90:
            return "Red"
        elif timer == 30:
            return "Orange"
        return "Invalid"
from math import acos, degrees

class Solution:
    def internalAngles(self, sides: List[int]) -> List[float]:
        a,b,c=sorted(sides)
        if a+b<=c: return []
        f=lambda x,y,z: degrees(acos(max(-1,min(1,(y*y+z*z-x*x)/(2*y*z)))))
        return sorted([f(a,b,c),f(b,a,c),f(c,a,b)])
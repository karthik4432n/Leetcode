class Solution:
    def moveZeroes(self, a: List[int]) -> None:
        k=0
        for x in a:
            if x:
                a[k]=x
                k+=1
        while k<len(a):
            a[k]=0
            k+=1
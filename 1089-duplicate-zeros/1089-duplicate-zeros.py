class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        n=len(arr)
        a=[0]*n
        b=0
        for i in arr:
            if b==n:
                break
            if i==0:
                a[b]=0
                b+=1
                if b==n:
                    break
                a[b]=0
                b+=1
            else:
                a[b]=i
                b+=1
        arr[:]=a
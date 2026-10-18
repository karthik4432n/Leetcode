class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        c=0
        for x in operations:
            if '+' in x:
                c+=1
            else:
                c-=1
        return c
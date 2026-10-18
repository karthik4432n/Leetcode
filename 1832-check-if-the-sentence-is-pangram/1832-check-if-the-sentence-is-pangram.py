class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        a=set(sentence)
        return len(a)==26
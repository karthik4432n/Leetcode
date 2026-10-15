class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        v=set('aeiouAEIOU')
        ans=[]
        for i,w in enumerate(sentence.split(),1):
            if w[0] not in v:
                w=w[1:]+w[0]
            ans.append(w[0:]+'ma'+'a'*i)
        return ' '.join(ans)
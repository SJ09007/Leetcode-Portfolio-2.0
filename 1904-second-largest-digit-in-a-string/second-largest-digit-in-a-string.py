class Solution:
    def secondHighest(self, s: str) -> int:
        a=set()
        for i in s:
            if i.isdigit():
                a.add(int(i))
        if len(a)>=2:
            b=sorted(a)
            return b[-2]
        return -1        
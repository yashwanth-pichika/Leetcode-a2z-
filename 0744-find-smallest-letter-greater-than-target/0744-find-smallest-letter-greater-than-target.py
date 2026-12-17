class Solution:
    def nextGreatestLetter(self, l: list[str], t: str) -> str:
 

        for i in l:
            if i>t:
                return i
        return l[0]

                
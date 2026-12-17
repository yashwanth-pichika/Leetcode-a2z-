class Solution:
    def nextGreatestLetter(self, le: list[str], t: str) -> str:
        if t>=le[len(le)-1]:
            return le[0]
        res=""
        l=0
        r=len(le)-1
        while(l<=r):
            mid=l+(r-l)//2
            if le[mid]>t:
                res=le[mid]
                r=mid-1
            else :
                l=mid+1
        return res
                
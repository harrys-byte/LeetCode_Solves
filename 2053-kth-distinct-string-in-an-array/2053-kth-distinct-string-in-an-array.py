class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        L=[]

        for i in arr:
            if arr.count(i)==1:
                L.append(i)
        
        if len(L)<k:
            return ""
        else:
            return L[k-1]


        
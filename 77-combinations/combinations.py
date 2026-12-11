class Solution(object):
    def backtrack(self,l,f,n,k,result):
        if len(l)==k:
            result.append(l[:])
            return
        aSL=k-len(l)
        options=n-f+1
        for i in range(f,f+(options-aSL)+1):
            l.append(i)
            self.backtrack(l,i+1,n,k,result)
            l.pop()

            
            

    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        result=[]
        l=[]
        self.backtrack(l,1,n,k,result)
        return result
        
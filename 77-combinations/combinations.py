class Solution(object):
    def backtrack(self,l,f,n,k,result):
        if len(l)==k:
            result.append(l[:])
            return

        for i in range(f,n+1):
            l.append(i)
            self.backtrack(l,i+1,n,k,result)
            l.pop(len(l)-1)

            
            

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
        
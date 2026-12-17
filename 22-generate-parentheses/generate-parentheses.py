from collections import deque
class Solution(object):
    def validateString(self,st):
        count=0
        for i in range(len(st)):
            if st[i]=="(":
                count+=1
            else:
                count-=1
            if count<0:
                return False
        return count==0

    # def generateParenthesisHelper(self,curr,n,res):
    #     if len(curr)==2*n:
    #         if self.validateString(curr):
    #             res.append(curr)
    #         return
        
    #     self.generateParenthesisHelper(curr+"(",n,res)
    #     self.generateParenthesisHelper(curr+")",n,res)



    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res=[]
        queue=deque()
        queue.append("")

        while queue:
            curr=queue.popleft()
            if len(curr)==2*n:
                if self.validateString(curr):
                    res.append(curr)
                continue
        
            queue.append(curr+"(")
            queue.append(curr+")")
        return list(res)
        
        
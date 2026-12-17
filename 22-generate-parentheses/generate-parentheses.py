class Solution(object):
    def validateString(self,st):
        count=0
        # if st and st[0]==")":
        #     return False
        for i in range(len(st)):

            if st[i]=="(":
                count+=1
            else:
                count-=1
        
            if count<0:
                return False
        return count==0

    def generateParenthesisHelper(self,curr,n,res):
        if len(curr)==2*n:
            if self.validateString(curr):
                res.append(curr)
            return 
        self.generateParenthesisHelper(curr+"(",n,res)
        self.generateParenthesisHelper(curr+")",n,res)


    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res=[]
        self.generateParenthesisHelper("",n,res)
        return res



        

        
        
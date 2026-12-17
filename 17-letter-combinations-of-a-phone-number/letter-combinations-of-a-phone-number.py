class Solution(object):
    def backtrack(self,idx,s,digits,res,map):
        if len(digits)==len(s):
            res.append("".join(s))
            return 
        
        c=map[digits[idx]]
        for i in c:
            s.append(i)
            self.backtrack(idx+1,s,digits,res,map)
            s.pop()

    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        res=[]
        # if len(digits)==0:
        #     return res
        
        map={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz",
        }

        self.backtrack(0,[],digits,res,map)
        return res
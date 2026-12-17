# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        stack=[]
        stack.append(p)
        stack.append(q)

        while stack:
            f=stack.pop()
            s=stack.pop()
            if f is None and s is None:
                continue
            
            if f is None or s is None:
                return False
            
            if f.val!=s.val:
                return False
        
            stack.append(f.left)
            stack.append(s.left)

            stack.append(f.right)
            stack.append(s.right)
                
                
        return True
        
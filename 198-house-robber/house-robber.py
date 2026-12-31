class Solution(object):
    def dp(self,nums,i,cache):
        if i==0:
            return nums[0]
        if i==1:
            return max(nums[0],nums[1])

        if i in cache:
            return cache[i]
        cache[i]=max(nums[i]+self.dp(nums,i-2,cache) ,self.dp(nums,i-1,cache))
        return cache[i]
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cache={}
        return self.dp(nums,len(nums)-1,cache)
       
        
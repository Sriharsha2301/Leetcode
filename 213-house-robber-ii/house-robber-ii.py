class Solution(object):
    def dp(self,nums,i,cache):
        if i==0:
            return nums[0]
        if i==1:
            return max(nums[0],nums[1])
        
        if i in cache:
            return cache[i]
        
        cache[i]=max(self.dp(nums,i-1,cache),nums[i]+self.dp(nums,i-2,cache))
        return cache[i]

    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        if n==0:
            return 0
        if n==1:
            return nums[0]
        
        arr1=nums[:n-1]
        arr2=nums[1:n]

        cache1={}
        cache2={}

        ans1=self.dp(arr1,len(arr1)-1,cache1)
        ans2=self.dp(arr2,len(arr2)-1,cache2)
        return max(ans1,ans2)
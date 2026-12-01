class Solution(object):
    def maxCrossingSum(self,nums,start,mid,end):
        leftSum=float('-inf')
        total=0

        for  i in range(mid,start-1,-1):
            total+=nums[i]
            leftSum=max(leftSum,total)

        rightSum=float('-inf')
        total =0
        for i in range(mid+1,end+1):
            total+=nums[i]
            rightSum=max(rightSum,total)
        return leftSum+rightSum

    def maxHelper(self,nums,start,end):
        if start==end:
            return nums[start]
        mid = start + (end - start) // 2

        # Maximum subarray in left half
        left = self.maxHelper(nums, start, mid)

        # Maximum subarray in right half
        right = self.maxHelper(nums, mid + 1, end)

        # Maximum subarray crossing the middle
        crossing = self.maxCrossingSum(nums, start, mid, end)

        return max(left, right, crossing)
        





        
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0
    
        return self.maxHelper(nums,0,len(nums)-1)

            


        
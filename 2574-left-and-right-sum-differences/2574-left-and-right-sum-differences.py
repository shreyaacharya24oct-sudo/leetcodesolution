class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
      totalsum=sum(nums)
      leftsum=0
      res=[]
      for num in nums:
        rightsum=totalsum-num-leftsum
        res.append(abs(leftsum-rightsum))
        leftsum+=num
      return res
    
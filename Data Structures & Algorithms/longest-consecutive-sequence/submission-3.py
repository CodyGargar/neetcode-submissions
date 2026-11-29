class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0 

        nums = sorted(list(set(nums)))
        longest = 1

        curr = 1
        print(nums)
        for x in range(len(nums)-1):
            if(nums[x] == nums[x+1] - 1):
                curr+=1
                if(curr > longest):
                    longest = curr
            else:
                curr = 1
        
        return longest

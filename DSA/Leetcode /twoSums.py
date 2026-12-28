class Solution(object):
    def twoSum(self, nums, target):
        hashtable={}
        for i in range (len(nums)):
            hashtable[nums[i]]=i
        for i in range (len(nums)):
            comp=target-nums[i]
            if comp in hashtable and hashtable[comp]!=i:
                return [i ,hashtable[comp]]
        return []

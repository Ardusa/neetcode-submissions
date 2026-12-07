class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftPtr, rightPtr = 0, len(nums) - 1
        left, right = 1, 1
        out = [1] * len(nums)

        while leftPtr < len(nums):
            out[leftPtr] *= left
            out[rightPtr] *= right

            # now we calculate the new left and right then move pointers

            left *= nums[leftPtr]
            leftPtr += 1

            right *= nums[rightPtr]
            rightPtr -= 1
        
        return out
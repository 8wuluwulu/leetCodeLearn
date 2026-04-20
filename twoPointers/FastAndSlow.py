# Задача - дан массив, нужно без создания доп. массива переместить все нули в конец массива

def inplace(nums: list[int]) -> list[int]:
    fast = 0
    slow = 0
    while fast < len(nums):
        # логика движения указателей
        if (nums[fast != 0]):
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
        fast += 1
    return nums
    

# Задача - Дан отсортированный массив, нужно вывести индексы тех элементов массива, сумма которых будет равна target

def two_sum(nums: list[int], target: int) -> list[int]:
    l = 0
    r = len(nums) - 1
    while (l < r):
        currentSum = nums[l] + nums[r]
        if (currentSum == target):
            return [l, r]
        elif (currentSum < target):
            l += 1
        else:
            r -= 1
    return [-1, -1]



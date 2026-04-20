# Задача - дан массив и число k, вернуть максимальную сумму k подряд идущих элементов

def k_elements_max_sum(nums: list[int], k: int) -> int:
    window_sum = 0
    for i in range(k):
        window_sum += nums[i]
    
    max_sum = window_sum

    for r in range(k, len(nums)):
         l = r - k
         window_sum = window_sum + nums[r] - nums[l]
         max_sum = max(window_sum, max_sum)
    return max_sum

# Задача - дан массив и число k, вернуть максимальное произведение k подряд идущих элементов

def k_elements_max_product(nums: list[int], k: int) -> int:
    window_product = 1
    for i in range(k):
        window_product *= nums[i]

    max_product = window_product

    for r in range(k, len(nums)):
        l = r - k
        window_product = (window_product * nums[r]) // nums[l]
        max_product = max(max_product, window_product)
    return max_product
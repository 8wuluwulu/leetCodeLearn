# Задача - даны два отсортированных массива, вернуть все их общие элементы

def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    p1 = 0
    p2 = 0
    result = []
    while p1 <= len(nums1) and p2 <= len(nums2):
        if (nums1[p1] < nums2[p2]):
            p1 += 1
        if (nums1[p1] > nums2[p2]):
            p2 += 1
        else:
            result.append(nums1[p1])
            p1 += 1
            p2 += 1
    return result

# Задача - Даны два отсортированных массива nums1 и nums2. Нужно объединить их в один отсортированный массив

def sum_massive(nums1: list[int], nums2: list[int]) -> list[int]:
    p1 = 0
    p2 = 0
    result_massive = []
    while p1 < len(nums1) and p2 < len(nums2):
        if (nums1[p1] < nums2[p2]):
            result_massive.append(nums1[p1])
            p1 += 1
        elif (nums1[p1] > nums2[p2]):
            result_massive.append(nums2[p2])
            p2 += 1
        else:
            result_massive.append(nums1[p1])
            result_massive.append(nums2[p2])
            p1 += 1
            p2 += 2
    result_massive.extend(nums1[p1:])
    result_massive.extend(nums2[p2:])
    return result_massive
# Дан список размера N, все элементы которого, кроме одного, упорядочены
# по убыванию. Восстановить порядок, переместив нарушающий элемент.


def is_descending(nums):
    return all(left >= right for left, right in zip(nums, nums[1:]))


def move_out_of_order(nums):
    for i in range(len(nums) - 1):
        if nums[i] >= nums[i + 1]:
            continue

        # В первой паре с нарушением порядка лишним может быть любой элемент.
        for candidate in (i, i + 1):
            copy = nums.copy()
            value = copy.pop(candidate)
            if is_descending(copy):
                pos = 0
                while pos < len(copy) and copy[pos] >= value:
                    pos += 1
                copy.insert(pos, value)
                return copy

        raise ValueError("Одного перемещения недостаточно.")

    return nums


text = input("Введите элементы списка через пробел: ")
nums = []
for part in text.split():
    nums.append(float(part))
print("Исходный список:", nums)
try:
    result = move_out_of_order(nums)
    print("Результирующий список:", result)
except ValueError as error:
    print(error)

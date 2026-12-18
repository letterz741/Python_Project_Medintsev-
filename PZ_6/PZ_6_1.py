# Дан список размера N и целые числа K и L (1 < K < L < N).
# Найти среднее арифметическое элементов с номерами от K до L включительно.

text = input("Введите элементы списка через пробел: ")
nums = []
for part in text.split():
    nums.append(float(part))
k = int(input("Введите K: "))
l = int(input("Введите L: "))

print("Исходный список:", nums)
if 1 < k < l < len(nums):
    part = nums[k - 1:l]
    print("Элементы с номерами от K до L:", part)
    print("Среднее арифметическое:", sum(part) / len(part))
else:
    print("Требуется 1 < K < L < N.")

# Дан целочисленный список размера N. Найти максимальное количество
# его одинаковых элементов.

text = input("Введите целые числа через пробел: ")
nums = []
for part in text.split():
    nums.append(int(part))
print("Исходный список:", nums)

counts = {}
for num in nums:
    counts[num] = counts.get(num, 0) + 1

best = max(counts.values(), default=0)
result = [num for num, count in counts.items() if count == best]
print("Элементы с максимальной частотой:", result)
print("Максимальное количество одинаковых элементов:", best)

import sys
nums = []

with open(sys.argv[1], "r") as file:
    for line in file:
        nums.append(int(line))

nums.sort()

middle = nums[len(nums) // 2]

moves = 0

for number in nums:
    moves = moves + abs(number - middle)

if moves <= 20:
    print(moves)
else:
    print("20 ходов недостаточно для приведения всех элементов массива к одному числу")


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        other_half = {}

        for i in range(len(numbers)):
            if target - numbers[i] in other_half:
                return [other_half[target - numbers[i]] + 1, i + 1]
            else:
                other_half[numbers[i]] = i
        print(other_half)

        
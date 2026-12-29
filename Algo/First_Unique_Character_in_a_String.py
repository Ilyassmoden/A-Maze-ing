class Solution:
    def firstUniqChar(self, s: str) -> int:
        list_char = {}
        j = 0
        for i in s:
            if i not in list_char:
                list_char[i] = set()
                list_char[i].add(1)
            else:
                list_char[i].add(list_char[i].pop() + 1)
        print(list_char)
        for char ,i in list_char.items():
            if i == {1}:
                for index, j in enumerate(s):
                    if j == char:
                        return index
        return -1
     #list(list_char).index(min(list_char, key=list_char.get))
solution = Solution()
print(solution.firstUniqChar("aabb"))
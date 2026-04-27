class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        idx = 0
        n = len(strs)
        for i in range(len(strs[0])):
            cur = strs[0][idx]
            for j in range(1, len(strs)):
                if idx >= len(strs[j]) or strs[j][idx] != cur:
                    return strs[0][:idx]
            idx += 1
        return strs[0]
                    
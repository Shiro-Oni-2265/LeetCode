class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}
        # Count the number of occurrences
        for s in arr:
            count[s] = count.get(s, 0) + 1
        # Filter for elements that appear exactly once
        distinct = []
        for s in arr:
            if count[s] == 1:
                distinct.append(s)
        # Returns the k-th element
        if len(distinct) < k:
            return ""
        return distinct[k - 1]
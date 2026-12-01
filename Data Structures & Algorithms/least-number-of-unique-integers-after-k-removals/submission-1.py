class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        freq = Counter(arr)

        heap = []

        for f in freq:
            heapq.heappush(heap, (freq[f], f))
        
        temp = k

        while heap or temp > 0:
            if heap[0][0] > temp:
                break
            
            temp -= heapq.heappop(heap)[0]
        
        return len(heap)
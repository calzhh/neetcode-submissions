class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # Greedy choose a rule and then don't look back 

        if len(hand) % groupSize != 0:
            return False
        count = {}
        for element in hand:
            count[element] = count.get(element, 0) + 1

        minH = list(count.keys())
        heapq.heapify(minH)
        while minH:
            first = minH[0]

            for i in range(first, first + groupSize):
                if i not in count:
                    return False
                count[i] -= 1
                if count[i] == 0:
                    if i != minH[0]:
                        return False
                    heapq.heappop(minH)
        return True
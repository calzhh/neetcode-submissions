class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # Greedy choose a rule and then don't look back 

        if len(hand) % groupSize != 0:
            return False
        count = {}
        for element in hand:
            count[element] = count.get(element, 0) + 1

        hand = sorted(hand)
        for index, number in enumerate(hand):
            if count[number]:
                for j in range(number, number + groupSize):
                    if not count.get(j,0):
                        return False
                    count[j] -= 1

        return True
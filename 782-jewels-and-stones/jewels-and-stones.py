class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        count = 0

        freq={}

        for stone in stones:
            freq[stone] = freq.get(stone, 0) + 1


        for jewel in jewels:
            count = count + freq.get(jewel, 0)


        return count        
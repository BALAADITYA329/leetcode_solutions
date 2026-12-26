class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on =set()
        for i in bulbs:
            if i in on:
                on.remove(i)
            else:
                on.add(i)
        return sorted(on)
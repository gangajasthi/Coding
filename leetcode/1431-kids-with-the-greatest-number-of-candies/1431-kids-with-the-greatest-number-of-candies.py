class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        k=[]
        for i in range(len(candies)):
            if candies[i]+extraCandies>=max(candies):
                k.append(True)
            else:
                k.append(False)
        return k

        
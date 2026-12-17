class Solution:
    def findComplement(self, num: int) -> int:
        bin_str=format(num,'b')
        flipped = "".join('0' if bit == '1' else '1' for bit in bin_str)
        return int(flipped, 2)


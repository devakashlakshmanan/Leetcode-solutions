class Solution:
    def nextGreaterElement(self, a: list[int], b: list[int]) -> list[int]:
        return [next((y for y in b[b.index(x):]if y>x),-1) for x in a]
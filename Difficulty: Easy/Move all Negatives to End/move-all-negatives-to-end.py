class Solution:
    def segregateElements(self, arr):
        positive = []
        negative = []

        for num in arr:
            if num >= 0:
                positive.append(num)
            else:
                negative.append(num)

        arr[:] = positive + negative
        
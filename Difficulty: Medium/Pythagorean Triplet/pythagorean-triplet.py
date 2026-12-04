
class Solution:
    def pythagoreanTriplet(self, arr):
        arr = set(x*x for x in arr if x > 0)

        for c in arr:
            for a in arr:
                b = c - a

                if b > 0 and b in arr and a != b:
                    return True

        return False

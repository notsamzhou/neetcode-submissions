class Solution:
    def nthUglyNumber(self, n: int) -> int:
        
        products = [1] * n

        i2, i3, i5 = 0, 0, 0

        for i in range(1, n):
            value = min(products[i2] * 2, products[i3] * 3, products[i5] * 5)

            products[i] = value
            if value == products[i2] * 2:
                i2 += 1

            if value == products[i3] * 3:
                i3 += 1

            if value == products[i5] * 5:
                i5 += 1



        return products[-1]

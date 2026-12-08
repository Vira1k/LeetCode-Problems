class Solution(object):
    def reverse(self, x):
        if x == -2147483648:
            return 0

        sign = -1 if x < 0 else 1
        x = abs(x)
        reverse = 0

        while x > 0:
            ld = x % 10

            if reverse > (2147483647 - ld) // 10:
                return 0

            reverse = reverse * 10 + ld
            x //= 10

        return reverse * sign
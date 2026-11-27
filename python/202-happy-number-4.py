class Solution:
    def isHappy(self, n: int) -> bool:
        def next_number(num):
            nxt = 0

            while num:
                digit = num % 10
                num //= 10
                nxt += digit**2

            return nxt

        slow = next_number(n)
        fast = next_number(next_number(n))

        while True:
            if slow == 1 or fast == 1:
                return True

            if slow == fast:
                return False

            slow = next_number(slow)
            fast = next_number(next_number(fast))

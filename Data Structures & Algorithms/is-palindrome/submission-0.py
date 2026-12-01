class Solution:
    def isPalindrome(self, s: str) -> bool:

        left = 0
        right = len(s) - 1

        while left < right:

            # Skip non-alphanumeric from left
            while left < right and not (
                ('A' <= s[left] <= 'Z') or
                ('a' <= s[left] <= 'z') or
                ('0' <= s[left] <= '9')
            ):
                left += 1

            # Skip non-alphanumeric from right
            while left < right and not (
                ('A' <= s[right] <= 'Z') or
                ('a' <= s[right] <= 'z') or
                ('0' <= s[right] <= '9')
            ):
                right -= 1

            # Convert uppercase to lowercase
            if 'A' <= s[left] <= 'Z':
                left_char = chr(ord(s[left]) + 32)
            else:
                left_char = s[left]

            if 'A' <= s[right] <= 'Z':
                right_char = chr(ord(s[right]) + 32)
            else:
                right_char = s[right]

            # Compare characters
            if left_char != right_char:
                return False

            left += 1
            right -= 1

        return True

class Solution:
    def isPalindrome(self, s: str) -> bool:

        # Convert the string to lowercase
        s = s.lower()

        # Remove spaces and special characters
        s = ''.join(char for char in s if char.isalnum())

        # Check if the string reads the same forward and backward
        return s == s[::-1]

        
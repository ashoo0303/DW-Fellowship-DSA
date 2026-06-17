class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        # Mobile keypad ki mapping
    phone_map = {
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
    }

    result = []

    # Helper function
    def backtrack(index, current_combination):
        # Base Case: Agar combination ki length input digits ke barabar ho gayi,
        # iska matlab humne har button ka ek letter chunn liya hai.
        if index == len(digits):
            # List of characters ko jor kar ek string banayein aur save karein
            result.append("".join(current_combination))
            return

        # Current button (digit) check karein
        current_digit = digits[index]
        possible_letters = phone_map[current_digit]

        # Us button ke har letter ke liye loop chalayein
        for letter in possible_letters:
            # Choice: Letter ko current raste mein shamil karein
            current_combination.append(letter)

            # Recursion: Agle button (index + 1) ke liye function call karein
            backtrack(index + 1, current_combination)

            # Backtrack: Aakhri letter nikal dein taake doosre letters try hon
            current_combination.pop()

    # Shuruwaati call: index 0 aur khali combination ke sath
    backtrack(0, [])

    return result
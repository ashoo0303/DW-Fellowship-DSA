class Solution(object):
    def partition(self, s):
        """
        :type s: str
        :rtype: List[List[str]]
        """
        result = []
        
        # Helper function check karne ke liye ke string palindrome hai ya nahi
    def is_palindrome(sub):
        return sub == sub[::-1]

    def backtrack(start_index, current_partition):
        # Base Case: Agar hum string ke aakhir tak pohanch gaye hain,
        # iska matlab hamara partition successful raha!
        if start_index == len(s):
            result.append(list(current_partition))
            return

        # Hum start_index se le kar string ke aakhir tak har possible cut try karenge
        for end_index in range(start_index + 1, len(s) + 1):
            # String ka ek hissa (substring) nikal kar check karein
            substring = s[start_index:end_index]

            # Agar yeh hissa palindrome hai, tabhi hum is raste par aage barhenge
            if is_palindrome(substring):
                # Choice: Substring ko partition mein daalein
                current_partition.append(substring)

                # Recursion: Bachi hui string ke liye same process repeat karein
                backtrack(end_index, current_partition)

                # Backtrack: Aakhri hissa nikal dein taake naye cuts try kiye ja sakein
                current_partition.pop()

    # Shuruwaati call: index 0 aur khali partition ke sath
    backtrack(0, [])

    return result
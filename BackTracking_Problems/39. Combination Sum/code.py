   
def combinationSum(self, candidates, target):
    """
    :type candidates: List[int]
    :type target: int
    :rtype: List[List[int]]
    """
    result = []
    
    # Ek helper function jo hamare liye combinations dhoondega
    def backtrack(start_index, current_combination, current_sum):
        # Base Case 1: Agar sum bilkul target ke barabar ho gaya, toh combination theek hai!
        if current_sum == target:
            # current_combination ki ek copy banani zaroori hai, warna list reference overwrite ho jayega
            result.append(list(current_combination))
            return

        # Base Case 2: Agar sum target se zyada ho gaya, toh yeh rasta ghalat hai, wapas jao (backtrack)
        if current_sum > target:
            return

        # candidates ko loop karein, start_index se shuru karke (taake peeche wale numbers dobara na lein aur duplicate combinations na banein)
        for i in range(start_index, len(candidates)):
            # Choice: Number ko current combination mein daalein
            current_combination.append(candidates[i])

            # Recursion: Dobara function call karein.
            # Note: Humne 'i' hi pass kiya hai (i + 1 nahi) kyunke hum same number dobara use kar sakte hain!
            backtrack(i, current_combination, current_sum + candidates[i])

            # Backtrack (Undo): Aakhri add kiya hua number nikal dein taake loop agle numbers ko bhi try kar sake
            current_combination.pop()

    # Shuruwaati call: index 0, khali combination, aur 0 sum ke sath
    backtrack(0, [], 0)

    return result
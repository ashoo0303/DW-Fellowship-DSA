    # Step 1: Array ko sort karna bohot zaroori hai taake duplicates sath aa jayein
    nums.sort()

    def backtrack(start_index, current_subset):
        # Har qadam par jo bhi subset banega, usay result mein save kar lein
        # (Subsets problem mein koi target sum nahi hota, har state ek valid subset hai)
        result.append(list(current_subset))

        for i in range(start_index, len(nums)):
            # Step 2: DUPLICATE PRUNING
            # Agar hum current level par pehle wali choice dobara dekh rahe hain, toh skip karein
            if i > start_index and nums[i] == nums[i - 1]:
                continue

            # Choice: Number ko subset mein shamil karein
            current_subset.append(nums[i])

            # Recursion: Agle elements ke liye call karein
            backtrack(i + 1, current_subset)

            # Backtrack: Aakhri number nikal dein taake naye combinations ban sakein
            current_subset.pop()

    # Shuruwaati call
    backtrack(0, [])

    return result
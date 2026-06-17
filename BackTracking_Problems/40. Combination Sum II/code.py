    # Step 1: List ko sort karna bohot zaroori hai taake duplicates sath aa jayein
    candidates.sort()

    def backtrack(start_index, current_combination, current_sum):
        # Base Case 1: Target mil gaya!
        if current_sum == target:
            result.append(list(current_combination))
            return

        # Base Case 2: Sum target se barh gaya, rasta ghalat hai
        if current_sum > target:
            return

        for i in range(start_index, len(candidates)):
            # Step 2: DUPLICATE PRUNING (Sab se ahem logic)
            # Agar hum same level par hain aur current number pichle number jaisa hai, toh is raste ko skip karein
            if i > start_index and candidates[i] == candidates[i - 1]:
                continue

            current_combination.append(candidates[i])

            # Step 3: Agli call mein 'i + 1' pass karein, kyunke ek number sirf ek baar use hoga
            backtrack(i + 1, current_combination, current_sum + candidates[i])

            # Backtrack: Aakhri number nikal dein
            current_combination.pop()

    # Shuruwaati call
    backtrack(0, [], 0)

    return result
def wonderfulSubstrings(word: str) -> int:
    result = 0
    state = 0b00000_00000

    counts_by_state = [ 0 for _ in range(1 << 10) ]
    counts_by_state[state] = 1

    palindrome_states = [ 0b00000_00000 ] + [ (1 << i) for i in range(10) ]

    for i in range(len(word)):
        digit = ord(word[i]) - ord('a')
        new_state = state ^ (1 << digit)

        for required_diff in palindrome_states:
            target_state = new_state ^ required_diff
            result += counts_by_state[target_state]

        counts_by_state[new_state] += 1
        state = new_state

    return result

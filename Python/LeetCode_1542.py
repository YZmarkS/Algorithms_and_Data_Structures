def longestAwesome(s: str) -> int:
    result = 0
    state = 0b00000_00000

    index_by_state = [ -2 for _ in range(1 << 10) ]
    index_by_state[state] = -1

    palindrome_states = [ 0b00000_00000 ] + [ (1 << i) for i in range(10) ]

    for i in range(len(s)):
        digit = int(s[i])
        new_state = state ^ (1 << digit)

        print(bin(new_state))

        if index_by_state[new_state] == -2:
            index_by_state[new_state] = i

        for required_diff in palindrome_states:
            target_state = new_state ^ required_diff
            if index_by_state[target_state] != -2:
                first_index = index_by_state[target_state]
                print(bin(target_state), first_index)
                result = max(result, i - first_index)

        state = new_state

    return result

"""
"3aabacbebebe" => "cbebebe"
"""

def SearchingSubstring(str):
    k = int(str[0])
    main_str = str[1:]

    longest_str = ""
    current_str = ""

    for i in range(len(main_str)):
        for j in range(i, len(main_str)):
            current_str = main_str[i:j+1]
            unique_chars = set(current_str)

            if len(unique_chars) == k:
                if len(current_str) > len(longest_str):
                    longest_str = current_str
    
    return longest_str

def SearchingSubstringV2(str):
    k = int(str[0])
    main_str = str[1:]

    longest_str = ""
    current_str = ""

    for i in range(len(main_str)):
        for j in range(i + 1, len(main_str) + 1):
            current_str = main_str[i:j] # a, aa, aab, aaba, aabac, aabacb, ..., aabacbebebe
            
            unique_chars = set(current_str) # a, a, ab, ab, abc, ..., abce

            if len(unique_chars) == k:
                if len(current_str) > len(longest_str):
                    longest_str = current_str
    return longest_str

def SearchingSubstringOptimizedWithSlidingWindow(str):
    k = int(str[0])
    main_str = str[1:]

    left = 0
    freq = {}
    best = ""

    for right, ch in enumerate(main_str):
        freq[ch] = freq.get(ch, 0) + 1


print(SearchingSubstringV2("3aabacbebebe"))

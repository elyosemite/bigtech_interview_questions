def SearchingChallenge(str):
    varOcg = 0

    for char in str:
        if char == '(':
            varOcg += 1
        elif char == ')':
            varOcg -= 1

            if varOcg < 0:
                return 0
    
    if varOcg == 0:
        return 1
    else:
        return 0

def SearchingChallengeV2(str):
    index = 0

    for char in str:
        if char == '(':
            index += 1
        elif char == ')':
            index -= 1

            if index < 0:
                return 0
    
    if index == 0:
        return 1
    else: 
        return 0

print(SearchingChallengeV2("(() => { () => (() => {})})"))

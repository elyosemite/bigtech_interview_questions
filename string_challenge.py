def StringChallenge(strParam):
    if not strParam:
        return ""
    
    result = ""
    count = 1
    # aaaaabbbbb
    for index in range(len(strParam)):
        if index == len(strParam) - 1 or strParam[index] != strParam[index + 1]:
            result += str(count) + strParam[index]
            count = 1
        else:
            count += 1
    return result

def StringChallengeV2(strParam):
    if not strParam:
        return ""
    
    result = ""
    count = 1

    for index in range(len(strParam)):
        if index == len(strParam) - 1 or strParam[index] != strParam[index + 1]:
            result += str(count) + strParam[index]
            count = 1
        else:
            count += 1
    return result

def StringChallengeV3(strParam):
    if not strParam:
        return ""
    
    result = ""
    count = 1

    # 0   1   2   3   4   5
    # A   A   A   B   B   B
    for index in range(len(strParam)):
        # 1) i is the index of last element?
        # 2) The value in i index is diferent to i + 1 index?
        if index == len(strParam) - 1 or strParam[index] != strParam[index + 1]:
            result += str(count) + strParam[index]
            count = 1 ## Reset count to 1
        else:
            count += 1 # 3


    return result

print(StringChallengeV2("AAABBB"))


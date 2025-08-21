from rewrite import REWRITE_FROM_LEFT

# Shortlex ordering
def shortlex(v, w):
    if len(v) == len(w):
        return v < w
    else:
        return len(v) < len(w)

# Returns a function that compares two elements and returns True,
# if the other one comes later in the input list 'elements'.
def arbitrary_ordering(elements):
    def ordering(a, b):
        return elements.index(a) < elements.index(b)
    return ordering

# Return a function that compares two strings with a shortlex ordering,
# where the base ordering is given by applying arbitrary_ordering to
# input list 'elements'/
def arbitrary_shortlex_ordering(elements):
    ordering = arbitrary_ordering(elements)
    def shortlex_ordering(v, w):
        if len(v) == len(w):
            for a, b in zip(v, w):
                if a != b:
                    return ordering(a, b)
            return False
        else:
            return len(v) < len(w)
    return shortlex_ordering

# Returns longest_common_prefix of the strings from the list 'strs'
def LONGEST_COMMON_PREFIX(strs):
    if len(strs) == 0:
        return ""
    current = strs[0]
    for i in range(1,len(strs)):
        temp = ""
        if len(current) == 0:\
            break
        for j in range(len(strs[i])):
            if j<len(current) and current[j] == strs[i][j]:
                temp+=current[j]
            else:
                break
        current = temp
    return current
s="aaaab"
def helper(s):
    for char in s:
        if s.count(char)==1:
            return char
    return "not char"
print(helper(s))
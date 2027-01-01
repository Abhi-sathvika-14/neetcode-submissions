class Solution:
    def isValid(self, s):
        a = []

        for i in s:
            if i == '(' or i == '{' or i == '[':
                a.append(i)

            else:
                if len(a) == 0:
                    return False

                b = a.pop()

                if i == ')' and b != '(':
                    return False
                elif i == '}' and b != '{':
                    return False
                elif i == ']' and b != '[':
                    return False

        if len(a) == 0:
            return True
        else:
            return False
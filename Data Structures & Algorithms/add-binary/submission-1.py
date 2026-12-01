class Solution:
    def addBinary(self, a: str, b: str) -> str:
        shorter, longer = (a, b) if len(a) < len(b) else (b, a)
        l = len(shorter)
        res = []
        carry = 0
        for n1, n2 in zip(reversed(shorter), reversed(longer)):
            n1 = int(n1)
            n2 = int(n2)
            summ = n1+n2+carry
            
            carry = 1 if summ >= 2 else 0
            
            summ %= 2
            res.append(str(summ))
        print(res, carry, longer[::-1])

        longer = longer[::-1]
        for i in range(len(shorter), len(longer)):
            print("@", i)
            curN = longer[i]
            if carry == 0:
                res.append(curN)
                continue

            if curN == '1' :
                res.append('0')
            else:
                res.append('1')
                carry = 0
        if carry:
            res.append("1")
        return "".join(reversed(res))

            

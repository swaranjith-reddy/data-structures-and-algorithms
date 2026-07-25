class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,value):
        self.stack.append(value)
    def pop(self):
        return self.stack.pop()
    def isempty(self):
        return self.stack==[]

def do_math(op,a,b):
    if op=='+':
        return a+b
    elif op=='-':
        return a-b
    elif op=='*':
        return a*b
    else:
        return a/b
#FOR ONLY SINGLE-DIGIT NUMBERS LIKE {512+4*+3-}    
def evaluate_postfix(exp):
    s=Stack()

    for ch in exp:
        if ch.isdigit():
            s.push(int(ch))
        else:
            b=s.pop()
            a=s.pop()
            s.push(do_math(ch,a,b))
    return s.pop()
#FOR MULTI DIGIT NUMBERS LIKE {12 5 2 + 8 * - 3 +}
"""def evaluate_postfix(exp):
    s = Stack()
    tokens = exp.split()   # 🔥 split by spaces

    for token in tokens:

        if token.isdigit():        # whole number
            s.push(int(token))

        else:                      # operator
            b = s.pop()
            a = s.pop()
            s.push(do_math(token, a, b))

    return s.pop()"""

exp=input("Enter Postfix expression:")
result=evaluate_postfix(exp)
print("Result is:",result)

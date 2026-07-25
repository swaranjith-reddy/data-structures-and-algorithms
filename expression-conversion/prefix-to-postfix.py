class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,value):
        self.stack.append(value)
    def pop(self):
        return self.stack.pop()
    def isempty(self):
        return self.stack==[]
    def peek(self):
        return self.stack[-1]

def precedence(op):
    if op=='+' or op=='-':
        return 1
    elif op=='*' or op=='/':
        return 2
    elif op=='^':
        return 3
    else:
        return 0

def infix_to_postfix(exp):
    s=Stack()
    postfix=[]

    for ch in exp:
        if ch.isalnum():
            postfix.append(ch)
        elif ch=='(':
            s.push(ch)
        elif ch==')':
            while not s.isempty() and s.peek()!='(':
                postfix.append(s.pop())
            s.pop()
        else:
            while (not s.isempty() and precedence(s.peek())>= precedence(ch)):
                postfix.append(s.pop())

            s.push(ch)
    while not s.isempty():
        postfix.append(s.pop())
    return postfix
exp=input("Enter Infix expression:")
result=infix_to_postfix(exp)
print("Postfix Expression is:","".join(result))

class MinStack:

    def __init__(self):
        self.stack=[]
        self.minStack=[]

    def push(self, val: int) -> None:
        self.stack.append(val)
        val=min(val,self.minStack[-1] if self.minStack else val)
        self.minStack.append(val)
        
    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]
        
    def getMin(self) -> int:
        return self.minStack[-1]
    
    def printS(self) ->None:
        print(self.stack)
        print(self.minStack[-1])
        
obj=MinStack()
obj.push(2)
obj.push(5)
obj.push(3)
obj.push(9)
obj.pop()
obj.top()
obj.printS()
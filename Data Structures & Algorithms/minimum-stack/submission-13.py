class MinStack:

    def __init__(self):
        self.stack = []
        self.minmum = 10
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.minmum:
            self.minmum = val

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        minmum = min(self.stack)

        return minmum
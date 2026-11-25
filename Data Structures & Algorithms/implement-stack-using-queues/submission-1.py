class MyStack:

    def __init__(self):
        self.s = deque()
        

    def push(self, x: int) -> None:
        self.s.append(x)
        for _ in range(len(self.s) - 1):
            self.s.append(self.s.popleft())
        

    def pop(self) -> int:
        return self.s.popleft()

    def top(self) -> int:
        return self.s[0]

    def empty(self) -> bool:
        return len(self.s) == 0
        

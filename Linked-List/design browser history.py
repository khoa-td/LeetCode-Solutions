
class BrowserHistory:

    def __init__(self, homepage: str):

        self.data = [homepage]

        
        self.cur_idx = 0
        self.max_idx = 0

    def visit(self, url: str) -> None:
        self.cur_idx += 1
        if self.cur_idx == len(self.data):
            self.data.append(url)
        else:
            self.data[self.cur_idx] = url
        
        self.max_idx = self.cur_idx

    def back(self, steps: int) -> str:
        self.cur_idx = max(0, self.cur_idx - steps)

        return self.data[self.cur_idx]

    def forward(self, steps: int) -> str:
        self.cur_idx = min(self.max_idx, self.cur_idx + steps)

        return self.data[self.cur_idx]

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)
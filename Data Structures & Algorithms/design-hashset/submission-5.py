class MyHashSet:

    def __init__(self):
        self.s = 1000001 * [False]

    def add(self, key: int) -> None:
        self.s[key] = True
    def remove(self, key: int) -> None:
        self.s[key] = False

    def contains(self, key: int) -> bool:
        return self.s[key] 

'''
TC: O(1)
SC: O(1000000)
'''


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
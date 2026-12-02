class ListNode:
    def __init__(self, key: int, val: int):
        self.key=key
        self.val=val
        self.next=None

class MyHashMap:

    def __init__(self):
        self.data=[ListNode(-1,-1) for i in range(10000)]

    def put(self, key: int, value: int) -> None:
        index=key%len(self.data)
        curr=self.data[index]
        while curr.next:
            if key==curr.next.key:
                curr.next.val=value
                return
            curr=curr.next
        curr.next=ListNode(key,value)

    def get(self, key: int) -> int:
        index=key%len(self.data)
        curr=self.data[index].next
        while curr:
            if key==curr.key:
                return curr.val
            curr=curr.next
        return -1

    def remove(self, key: int) -> None:
        index=key%len(self.data)
        curr=self.data[index]
        while curr.next:
            if key==curr.next.key:
                curr.next=curr.next.next
                return
            curr=curr.next


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
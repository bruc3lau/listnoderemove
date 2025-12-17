# 给你一个链表，删除链表的倒数第 n 个结点，并且返回链表的头结点。
# 输入：head = [1,2,3,4,5], n = 2
# 输出：[1,2,3,5]

class Node:
    def __init__(self,value=0,next=None):
        self.next=next
        self.value=value

    pass

def solv(input,n):
    # node = Node()
    node=Node(0)
    node.next=input
    # tmp=node
    # while tmp.next:
    #     #
    #     if tmp.next
    #     pass
    # pass

    fast=slow=node
    for i in range(n):
        fast=fast.next
        pass

    while fast.next:
        fast=fast.next
        slow=slow.next
        pass

    #
    slow.next=slow.next.next

    return node.next


if __name__ == "__main__":
    Node()
    pass
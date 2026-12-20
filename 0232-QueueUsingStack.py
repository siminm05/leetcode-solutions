'''
232. Implement Queue using Stacks

Implement a first in first out (FIFO) queue using only two stacks. The implemented queue should support all the functions of a normal queue (push, peek, pop, and empty).

Implement the MyQueue class:
void push(int x) Pushes element x to the back of the queue.
int pop() Removes the element from the front of the queue and returns it.
int peek() Returns the element at the front of the queue.
boolean empty() Returns true if the queue is empty, false otherwise.

Notes:
You must use only standard operations of a stack, which means only push to top, peek/pop from top, size, and is empty operations are valid.
Depending on your language, the stack may not be supported natively. You may simulate a stack using a list or deque (double-ended queue) as long as you use only a stack's standard operations.

Constraints:
1 <= x <= 9
At most 100 calls will be made to push, pop, peek, and empty.
All the calls to pop and peek are valid.
'''

class MyQueue(object):

    def __init__(self):
        self.MyQueue = []

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        temp = []
        for i in range(0, len(self.MyQueue)):
            temp.append(self.MyQueue.pop()) 

        # 1 2 3   4
        self.MyQueue.append(x)
        for j in range(0, len(temp)):
            self.MyQueue.append(temp.pop())

    def pop(self):
        """
        :rtype: int
        """
        popped = self.MyQueue.pop()
        return popped
        

    def peek(self):
        """
        :rtype: int
        """
        return self.MyQueue[len(self.MyQueue)-1]
        

    def empty(self):
        """
        :rtype: bool
        """
        if len(self.MyQueue) == 0:
            return True
        return False
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()

'''
225. Implement Stack using Queues - EASY
Implement a last-in-first-out (LIFO) stack using only two queues. The implemented stack should support all the functions of a normal stack (push, top, pop, and empty).

Implement the MyStack class:
1. void push(int x) Pushes element x to the top of the stack.
2. int pop() Removes the element on the top of the stack and returns it.
3. int top() Returns the element on the top of the stack.
4. boolean empty() Returns true if the stack is empty, false otherwise.

Notes:
You must use only standard operations of a queue, which means that only push to back, peek/pop from front, size and is empty operations are valid.
Depending on your language, the queue may not be supported natively. You may simulate a queue using a list or deque (double-ended queue) as long as you use only a queue's standard operations.

Constraints:
1 <= x <= 9
At most 100 calls will be made to push, pop, top, and empty.
All the calls to pop and top are valid.
'''

def push(MyStack, x):
    MyStack.append(x)
    # for i in range(0, len(MyStack)-1):
    #     MyStack[i+1] = MyStack[i]
    # MyStack[0] = x
    for i in range(0, len(MyStack)-1):
        MyStack.append(MyStack.pop(0))

def pop(MyStack):
    popped = MyStack.pop(0)
    return popped

def top(MyStack):
    return MyStack[0]

def isempty(MyStack):
    if len(MyStack) == 0:
        return True
    return False

def main():
    inst = ["MyStack", "push", "push", "top", "pop", "empty"]
    list = [[], [1], [2], [], [], []]
    ans = []
    ans.append("null")
    MyStack = []
    for i in range(1, len(inst)):
        if inst[i] == "push":
            push(MyStack, list[i][0])
            ans.append("null")
        elif inst[i] == "top":
            ans.append(top(MyStack))
        elif inst[i] == "pop":
            ans.append(pop(MyStack))
        elif inst[i] == "empty":
            ans.append(isempty(MyStack))

    print(ans)

main()

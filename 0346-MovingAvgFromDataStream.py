'''
346. Moving Average from Data Stream - EASY
Given a stream of integers and a window size, calculate the moving average of all integers in the sliding window.

Implement the MovingAverage class:
MovingAverage(int size) Initializes the object with the size of the window size.
double next(int val) Returns the moving average of the last size values of the stream.

Constraints:
1 <= size <= 1000
-105 <= val <= 105
At most 104 calls will be made to next.
'''

def enqueue(ans, val):
    temp = [0] * (len(ans)+1)
    for i in range(len(ans)):
        temp[i] = ans[i]
    temp[-1] = val
    return temp

def deque(ans):
    return ans[1:]

def soln(list1, list2):
    k = list2[0][0]
    ans = []
    double = []
    double.append("null")

    for i in range(1, len(list1)):
        if list1[i] == "next":
            if len(ans) == k:
                ans = deque(ans)

            ans = enqueue(ans, list2[i][0])
            sum = 0
            for j in ans:
                sum += j
            double.append(round(sum/len(ans),5))

    return double

def main():
    list1 = ["MovingAverage", "next", "next", "next", "next"]
    list2 = [[3], [1], [10], [3], [5]]
    print(soln(list1, list2))
    #[null, 1.0, 5.5, 4.66667, 6.0]

main()


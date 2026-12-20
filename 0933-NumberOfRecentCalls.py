'''
933. Number of Recent Calls
You have a RecentCounter class which counts the number of recent requests within a certain time frame.

Implement the RecentCounter class:

RecentCounter() Initializes the counter with zero recent requests.
int ping(int t) Adds a new request at time t, where t represents some time in milliseconds, and returns the number of requests that have happened in the inclusive range [t - 3000, t], that is, the new request plus every earlier request that is no more than 3000 milliseconds older.
It is guaranteed that every call to ping uses a strictly larger value of t than the previous call.

Constraints:
1 <= t <= 109
Each test case will call ping with strictly increasing values of t.
At most 104 calls will be made to ping.
'''

def soln(list1, list2):
    count = 0
    counter = []
    final_soln = []

    for i in range(1, len(list1)):
        if list1[i] == "ping":
            t = list2[i][0]
            counter.append(t)

            while counter[0] < t - 3000:
                counter.pop(0)

            final_soln.append(len(counter))
    return final_soln

def main():
    list1 = ["RecentCounter", "ping", "ping", "ping","ping"]
    list2 = [[], [1], [100], [3001], [3002]]
    print(soln(list1, list2))

main()

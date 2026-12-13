'''
682. Baseball Game - EASY
You are keeping the scores for a baseball game with strange rules. At the beginning of the game, you start with an empty record.

You are given a list of strings operations, where operations[i] is the ith operation you must apply to the record and is one of the following:
1. An integer x - Record a new score of x.
2. '+' - Record a new score that is the sum of the previous two scores.
3. 'D' - Record a new score that is the double of the previous score.
4. 'C' - Invalidate the previous score, removing it from the record.
Return the sum of all the scores on the record after applying all the operations.
The test cases are generated such that the answer and all intermediate calculations fit in a 32-bit integer and that all operations are valid.

Constraints:
1 <= operations.length <= 1000
operations[i] is "C", "D", "+", or a string representing an integer in the range [-3 * 104, 3 * 104].
For operation "+", there will always be at least two previous scores on the record.
For operations "C" and "D", there will always be at least one previous score on the record.
'''


def game(ops):
    soln = []
    sum=0
    double=0
    total_sum = 0
    for i in range(0, len(ops)):
        if ops[i] == '+':
            sum = soln[-1] + soln[-2]
            soln.append(sum)
            # total_sum += sum
        elif ops[i] == "C":
            # total_sum -= soln[-1]
            soln.pop()
        elif ops[i] == "D":
            double = 2 * soln[-1]
            soln.append(double)
            # total_sum += double
        else:
            soln.append(int(ops[i]))
            # total_sum += int(ops[i])

    # print(soln)
    for j in range(0, len(soln)):
        total_sum += soln[j]
    return total_sum

def main():
    ops = ["5", "2", "C", "D", "+"]
    ops = ["5", "-2", "4", "C", "D", "9", "+", "+"]
    ops = ["1", "C"]
    print(game(ops))

main()'''

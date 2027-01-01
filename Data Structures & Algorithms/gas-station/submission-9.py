"""
Approach:
Thought about this one for a while, came up with the following.

your net gas at any gas station is given by gas[i] - cost[i]
if net<0 then you cannot make it to the next station starting at this station
lets say you decide to start at station s and make it to station i
then your accumulated gas is given by the sum of the net gas at each gas station within [s,i]
now lets assume that starting at s to i you cannot make it to the next station
in other words accumulated - cost[i] < 0
then the following must hold true:
[s,i] there is not a single gas station start that can give you a better accumulated gas count such that you can make it to the next gas station
therefore we can discard [s,i] as potential starting points
and since net[i] is also negative your next potential candidate starts at i+1
at which poitn your accumulated gas needs to reset.
if a solution exists, then global net >= 0 or sum(gas) >= sum(cost)
we can use this to guarantee a solution before our iterations
consider example 1
starting at  we cannot make it to the next gas station,
1 can make it to the next station accumulates zero gas
2 cannot make it to the next gas station from either 1 or 2 given by our greedy choice property or by noticing in this specific case thatstarting at 2 gives you no more fuel than starting at 1 does, and for our property we see that it would more likely hurt our gas count to attempt sooner starts less than i
as such we can attempt to start at 3
4 can make it to the next station with a net of 3
sum(gas)>sum(cost) -> 10>9
therefore a solution must exist and by process of elimination we can converge on a starting point of index 3 without reattempting travel from 3->0->1->2->3 but feel free to look at the example for definitive proof
now we implement - quick time complexity, if i manage to implement the algorithm as i've described, we're at most iterating the list once with no growing lists, keeping track of only our running times and makign comparisons so it shuold yield o(n) time and o(1) space all things considered whish me luck!
"""
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        #confirm a solution exists
        if sum(gas) < sum(cost):
            return -1
        candidate = 0
        gasC = 0
        
        for i in range(len(gas)):
            gasC += gas[i] - cost[i]  #tentitavely add gas at current station

            if gasC < 0:
                #can't make it to the next with what we have, reset and choose a next starter
                gasC = 0
                candidate = i+1
                
        return candidate









        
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
therefore a solution must exist

But why can we assume that starting at 3 will certainly get us all the way without missing gas at any previous station.

Lets go back to the example first
denote indices 0-3 as A B C D respectively
We started at A and saw that our tank didn't have enough to make it to the next station so we move on
we saw B made it to C with a non negative tank so we keep it as a tentative starting point and see how far it would take us
and C-> D was impossible starting at B.
what does this mean? 
it means that we are guaranteed to make it from B->C without any issues, iff we can make it to B, but that from B->C we have some negative tank which makes the travel impossible
Conceptually we then know that that B->C is possible no matter the case. or in other words the prefix sum is non negative over those points. 
now we've eliminated A B C as valid starting points and logically if a solution must exist and we are left with one possible candidate then it is safe to say that we have found our solution and needn't search further, for this case it is sufficient but to really solidify my understanding of greedy solutions I must make it clear for future reference and for anyone curious as well.

So we know that B>0 (non negative tank)
and D>0
and finally if a solution exists A+B+C+D>=0 MUST hold

we know that A<0 B>=0 B+C<0 A+B+C+D>=0 
if we rearange the last inequality we have -(A+B+C)<=D === -A-(B+C)
we know that A is negative and B + C is negative

conceptually for a second here(bear with me almost there) we have D>= -(negative tank) -(some negative tank)
then it holds that D>= tank + tank

and if we look at the assignments nad how we structured it. for this example we have
that D's left over tank MUST give you a leftover that is >= the sum of the tanks that came before it, A and B+C 

and thats all i got but generalizing it if we have a connection anywhere say itsa sequence L->O  that is preceeded by some other sequence B->F such that L is our starting index and L->F spans all of our gas stations in a circular order

Then, if we can show that L->O has a non negative sum, then that sequence must provide a sum greater then all of its predecessors.  

 we can converge on a starting point of index 3 without reattempting travel from 3->0->1->2->3 

feel free to look at the example for the simulation
now we implement - quick time complexity, if i manage to implement the algorithm as i've described, we're at most iterating the list once with no growing lists, keeping track of only our running times and makign comparisons so it shuold yield o(n) time and o(1) space all things considered whish me luck!

If you're reading this mess of a write up your a strong soul I congratulate you on making it to the end. -Royce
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









        
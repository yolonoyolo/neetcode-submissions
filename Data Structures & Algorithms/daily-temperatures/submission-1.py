"""
Straight forward enough problem, i'm commenting here to show my initial thought process, rigourously defend my approach and attempt to write bug free code(not syntax i'm still kinda learning python:|).

The problem in my own words:
We have a list of temperatures, and we want for ith day, to find the time in days until theres an increase in temperature. 

Constraint Assesment: we have quite a bit of leeway based on our input constraints, so we could be looking at a more expensive run time solution upwards of o(n) maybe n^2

Main observation is thatfor each day, we only care about the days that follow that are larger than itself. 

Immediately I'm thinking I can apply some sort of stack

Consider the following:
For each day, we add its temperature to a stack, not unlike a tetris of sorts with our own rules, if the incoming day has a larger temperature then we "eliminate" the lesser temperature from the stack, and we keep going on until it encounters a temperature larger then itself.

This approach would ensure that at the bottom of the stack you have your largest temperatures, given that regardless of input order the largest temperature would "eliminate" all other temperatures that come before it such that it can only be displaced or removed by a future larger temperature which follows the same line of reasoning that the problem requires

Take example one:
on the first day we push a temperature of 30 to our stack, it is empty so it stays
stack: 30
next iteration,
stack: 30 <- 38 and we see we have a larger temperature
so we can pop the 30 from the stack and put 38 in its stead
given that we want to calculate days where i+1 represents the next day, we can instead push indices onto the stack and reach their temperatures with their indices, and calculate the number of days any given day needs to wait given by their differences ie. stack: 0 <- 1 ans[0] = 1-0

Post solution before execution trace:
lets trace the solution I've written
def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = []
        for i in range(len(temperatures)):
            while stack and temperatures[i]>temperatures[stack[-1]]:
                resolved = stack.pop()
                ans[resolved] = i-resolved

        return ans
we start with an empty stack. immediately I left out the appending of the temperature and the answer list cannot be indexed before being given an initial size, so thats a nice catch, set the length of ans to our list size.
empty stack and answer

so we iterate over the list indices, lets take example one for our trace:
i: 0 stack is empty so we append it
i: 1 stack: 0 38>30 (temperatures[1] > stack[top] will omit this on future iterations) -> 0 is popped and answer[0] now holds 1-0 ->0
i: 2 stack: 1 30<38 we append it to the stack, and logic follows that 36 will pop only 30 and so on and so forth

(its a bit obvious and redundant to write out the rest of the trace, if the stack ever empties we blindly add the incoming temperatures)

Defending the approach:
the structure of the stack ensures that for any given day if there is a larger temperature that comes in on a later date and no earlier it will certainly be removed. or in other words, the stack will contain a non decreasing order in its lifetime, that also holds as an invariant in the for loop.

I'm sure i might have missed some edge cases but to the best of my ability i've provided an adequate solution that should be sufficient to pass the provided test cases

Outcome: ran flawlessly(for once:D)
runtime 75ms(doesn't mean much to me)
space and time complexity analysis for my solution:
looping over every temperature is a minimum requirement no getting around that, the inner while loop iterates until its either empty or current temperatures are larger then itself. 
the way i see it or the way it stands, the worst case we'll pop every element we append to the list. so that inner loop will at most run n times throughout the codes lifespan,  so its O(n+n) -> O(n) time
Space complexity, our stack can grow to be the size of the input list if there isn't any temperature that would reduce its size ever coming so auxiliary space complexit shows as O(n) as well
"""
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(set(temperatures)) == 0: return [0]
        n = len(temperatures)
        stack = []
        ans = [0]*n
        for i in range(n):
            while stack and temperatures[i]>temperatures[stack[-1]]:
                resolved = stack.pop()
                ans[resolved] = i-resolved
            stack.append(i)
        return ans


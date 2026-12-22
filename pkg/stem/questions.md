# Reinforcement learning

## Qset 01 · What can a score tell you?

### Q059

A robot can pick up a cup three ways. It tries one grip and scores 3 points. What does that score tell you about the other two grips?

#reinforcement-learning #feedback #decision-making #l0

### Q061

Your machine can make 2 parts this hour and none next hour. If you service it this hour, it can make 5 next hour. Which plan produces more parts by each deadline: one hour or two hours?

#reinforcement-learning #feedback #decision-making #l2

### Q060

A car learns to steer from videos of an expert driver. The expert never leaves the lane. Why might the car struggle to steer back after it drifts across the line?

#reinforcement-learning #feedback #decision-making #l1

### Q062

You update a thermostat. It predicts heat demand more accurately, but the power bill goes up. The weather and prices stayed the same. How would you find out what changed?

#reinforcement-learning #feedback #decision-making #l3

## Qset 02 · Choosing what to try

### Q063

Your robot knows where each move leads and how many points it earns. What does the robot still have to decide?

#reinforcement-learning #feedback #decision-making #l1

### Q064

A bag holds 2 red beads and 3 blue ones. You draw red, win, put the bead back and add 2 red beads. How much more likely are you to draw red next time?

#reinforcement-learning #feedback #decision-making #l2

### Q065

Three chess programs raise the score for a move. One won a game. One tried possible replies. One liked the next position. What would you record to tell the three methods apart?

#reinforcement-learning #feedback #decision-making #l3

### Q066

One robot chose its own practice tasks. Another learned from recordings. The first robot did better but had twice as much practice. How would you test whether choosing the tasks helped?

#reinforcement-learning #feedback #decision-making #l4

## Qset 03 · Policy, value and model

### Q067

A maze program chooses a move, predicts the next room and estimates the final score. Which job belongs to the policy, which to the model and which to the value function?

#reinforcement-learning #policy #value #models #l0

### Q069

You turn left 80% of the time. Half the left turns lead to mud. The right path stays dry. How does your chance of hitting mud change if you always turn left?

#reinforcement-learning #policy #value #models #l2

### Q071

A chess program cannot predict the next position. What could it learn from past games to estimate its chance of winning from here?

#reinforcement-learning #policy #value #models #l1

### Q073

A chess program rates board positions. It now gets a list of legal moves but cannot predict the positions they lead to. What could it store instead to help it choose a move?

#reinforcement-learning #policy #value #models #l3

### Q068

You and a new player each pay 1 point to enter the same room. You know the maze well. Why might the room be worth more to you?

#reinforcement-learning #policy #value #models #l1

### Q072

At a fork, the left path ends with 1 point. The right path ends with 5. How does your expected score change if you turn left 25% of the time instead of 75%?

#reinforcement-learning #policy #value #models #l2

### Q070

A robot has a map and a list of scores for each move. Both favor the same path. How could you test whether the robot uses the map without changing the scores?

#reinforcement-learning #policy #value #models #l3

### Q074

A game program predicts the result of each move and scores the last position it considers. It plays worse when it looks more moves ahead. How would you trace the problem to the predictions, the scores or both?

#reinforcement-learning #policy #value #models #l4

## Qset 04 · Learning from a move

### Q075

You consider moves A, B and C. You rate B highest but play C. Which move was greedy, and which one did your opponent get to answer?

#reinforcement-learning #games #self-play #l0

### Q076

Your chess program reaches a position it rates highly. The game is still in progress. What could go wrong if it raises the score for the previous position on that evidence?

#reinforcement-learning #games #self-play #l1

### Q077

You revise a win estimate by closing a quarter of the gap to a new estimate. What do you get moving from 30% toward 70%, and from 70% toward 30%?

#reinforcement-learning #games #self-play #l2

### Q078

One move always wins. The other always loses. A player tries the losing move in 10% of games. What win rate would you report for normal play and for play with those trials removed?

#reinforcement-learning #games #self-play #l3

## Qset 05 · Playing against different opponents

### Q080

You win 3 of 4 games from one position and 5 of 10 from a rotated copy. What is the combined win rate, and when is it reasonable to combine the results?

#reinforcement-learning #games #self-play #l2

### Q081

Turning the board does not change the rules. Your opponent always takes the top left square if it is free. Can you give a position where rotating the board changes your chance of winning?

#reinforcement-learning #games #self-play #l3

### Q079

A program keeps winning half its games against a copy of itself. Who else could it play to find out whether it has improved?

#reinforcement-learning #games #self-play #l1

### Q082

B beats A. C beats B. A beats C. You keep only the winner of each match. How could you tell whether the players are getting stronger or just taking turns winning?

#reinforcement-learning #games #self-play #l4

## Qset 06 · A first impression

### Q083

A slot machine has paid an average of 3 points so far. Your next pull pays 7. Which number is the new reward, and which is your earlier estimate?

#reinforcement-learning #bandits #exploration #l0

### Q084

Two machines pay random amounts. Their payout rules stay the same. Why might always picking the higher average so far keep you on the worse machine?

#reinforcement-learning #bandits #exploration #l1

## Qset 07 · Two ways to pick the favorite

### Q085

You have four moves and one clear favorite. On 80% of turns you play the favorite. On the rest you draw from all four with equal chances. How often do you play each move?

#reinforcement-learning #bandits #exploration #l2

### Q087

A player usually picks the top move but sometimes draws at random from all moves. The record shows the top move. What else would you need to know to tell how the player chose it?

#reinforcement-learning #bandits #exploration #l1

## Qset 08 · Ties and random choices

### Q088

Two of four moves tie for first. On 80% of turns you draw from the two leaders. Otherwise you draw from all four. Each draw is fair. How often do you play one of the leaders?

#reinforcement-learning #bandits #exploration #l2

### Q089

Both scores start at 0. Each machine’s score is its average payout so far. You pick a leader or draw at random. Your log reads A: 2, B: 1, A: −4, B: 3. Which turns must have been random draws?

#reinforcement-learning #bandits #exploration #l3

## Qset 09 · When exploration stops

### Q086

A always pays 1. B pays 0 or 4 with equal chances on each play. You try each once, then always pick the higher average. What is the chance you never play B again?

#reinforcement-learning #bandits #exploration #l3

### Q090

Two players explore on 10% of turns. One stops exploring after 100 turns. Otherwise both choose the higher average. How could changing only the gap between the machines’ true means reverse who earns more?

#reinforcement-learning #bandits #exploration #l4

## Qset 10 · Counts and weights

### Q091

You play machine A twice and B seven times. You play A once more. How many payouts now count toward A’s average?

#reinforcement-learning #bandits #estimation #l0

### Q093

You play two machines. A pays 4, B pays 9, then A pays −2 and 7. After each turn, what play count and average should you record for each machine?

#reinforcement-learning #bandits #estimation #l2

### Q094

Move an estimate toward each new reward. Close the whole gap the first time, half the second, a quarter the third. What weight does each reward have at the end, and how would you generalize the rule?

#reinforcement-learning #bandits #estimation #l3

### Q096

Start at 8. Every new payout is 0. Move the estimate a quarter of the way toward each payout. After how many pulls does the estimate first fall below 4?

#reinforcement-learning #bandits #estimation #l2

## Qset 11 · When the average changes

### Q092

Two machines both average 4 points. You played one twice and the other 200 times. Both now pay 10. Why do you need the play counts to update the averages?

#reinforcement-learning #bandits #estimation #l1

### Q097

Start with z = 0. Choose a fixed α with 0 < α < 1. For each reward R, set z ← z + α(1 − z). Then set Q ← Q + (α/z)(R − Q). After n steps, what weights does Q give the starting estimate and each reward?

#reinforcement-learning #bandits #estimation #l3

### Q095

After 10,000 plays, a machine starts paying more. You could move your estimate 10% toward each new payout. What do you gain and lose compared with averaging all payouts?

#reinforcement-learning #bandits #estimation #l1

### Q098

Your program gives new payouts more weight after a large prediction error. It sees only the machine it plays. How would you test whether it tracks real changes or chases the occasional jackpot?

#reinforcement-learning #bandits #estimation #l4

## Qset 12 · High starting estimates

### Q099

You give every machine a starting score of 10 before you play. What does the 10 represent?

#reinforcement-learning #bandits #exploration #optimism #l0

### Q100

You always play the machine with the highest score. Each score starts at 10, then tracks the average payout. Why might you try every machine once but miss a later improvement?

#reinforcement-learning #bandits #exploration #optimism #l1

### Q101

A, B and C start at 5. Pick the highest score. Break ties in alphabetical order. Each turn, move the chosen score halfway toward 1. Which machine do you pick on each of the first four turns?

#reinforcement-learning #bandits #exploration #optimism #l2

### Q102

Everyone tries each of three machines once, then picks the highest average. On turn 4, many more players pick the best machine. How could you test whether the shared timing explains the jump?

#reinforcement-learning #bandits #exploration #optimism #l3

## Qset 13 · Exploration bonuses

### Q103

On turn t a machine gets a bonus of √(ln t / N). N counts past plays of that machine. What happens to the bonus if you leave the machine alone for ten turns?

#reinforcement-learning #bandits #exploration #optimism #l1

### Q104

A averages 1.4 after 9 plays. B averages 0.6 after 1 play. On turn 11, add √(ln 11 / N) to each average, where N is that machine’s play count. Which machine scores higher?

#reinforcement-learning #bandits #exploration #optimism #l2

### Q105

A, B and C each paid once: 2, 1 and 0. On turn t, rank them by average + c√(ln t / plays). The leader on turn 4 pays 1. Which values of c ≥ 0 put a different machine ahead on turn 5?

#reinforcement-learning #bandits #exploration #optimism #l3

### Q106

You rank machines by average + √(2 ln t / plays) on turn t. You earn a high score. How would you test whether the formula also gives a reliable upper bound on each true mean?

#reinforcement-learning #bandits #exploration #optimism #l4

## Qset 14 · How softmax uses scores

### Q107

A player gives each move a weight of exp(score). The chance of each move depends on its share of the total weight. What can you tell from one move’s score of 4 alone?

#reinforcement-learning #bandits #policy-gradients #l0

### Q109

Two moves have softmax scores ln 3 and 0. What chance does each move have, and how could you calculate it using only the difference in scores?

#reinforcement-learning #bandits #policy-gradients #l2

### Q108

A player uses softmax to choose a move. You add 100 to every score. What happens to the chance of each move, and why?

#reinforcement-learning #bandits #policy-gradients #l1

### Q110

Let pᵢ = exp(hᵢ)/Σⱼ exp(hⱼ). Compare a change in score hᵢ with a change in another score hⱼ. What are the two partial derivatives of pᵢ? Check them with numbers.

#reinforcement-learning #bandits #policy-gradients #l3

## Qset 15 · Rewards and baselines

### Q111

A player raises a move’s score for rewards above a baseline and lowers it for rewards below that baseline. How could earning 5 points make the player less likely to repeat a move?

#reinforcement-learning #bandits #policy-gradients #l1

### Q112

A and B both start at 0. You choose B and earn 5 against a baseline of 3. Add 0.1(5 − 3)/2 to B and subtract it from A. What probability does softmax now give B?

#reinforcement-learning #bandits #policy-gradients #l2

### Q113

Draw A from a finite set with positive, differentiable probabilities pθ. Compare a fixed baseline b with a running average that includes the reward for A. How does the choice of baseline affect E[b∇θ log pθ(A)]?

#reinforcement-learning #bandits #policy-gradients #l3

### Q114

A learned baseline reduces the variance of the policy gradient estimate, but training slows down. How would you separate the effects of biased estimates, smaller updates and extra computation?

#reinforcement-learning #bandits #policy-gradients #l4

## Qset 16 · What is a signal worth?

### Q115

A light flashes. You choose a machine and see the payout. Your choice has no effect on later rounds. Which part of this bandit problem gives you context?

#reinforcement-learning #bandits #context #l0

### Q117

Red and blue are equally likely. On red, A pays 4 and B pays 1. On blue, A pays 0 and B pays 3. How much more can you earn on average if you see the color first?

#reinforcement-learning #bandits #context #l2

### Q120

A fair coin decides which of two doors hides a prize. A light points to the wrong door 20% of the time. How much does following the light improve your chance of winning over a blind guess?

#reinforcement-learning #bandits #context #l2

### Q118

Can a light change both machines’ expected payouts without helping you choose between them? Give a table for two colors. Change one entry to make the light useful.

#reinforcement-learning #bandits #context #l3

## Qset 17 · How today’s choice affects tomorrow

### Q116

A light tells you when all the machines will pay more. Why might the light be useless for choosing a machine?

#reinforcement-learning #bandits #context #l1

### Q119

A news site recommends stories to get clicks today. How might those choices change who comes back tomorrow?

#reinforcement-learning #bandits #context #l1

### Q121

Two games last two turns. Both pay the same amount for each color and move. In one game, your move changes the next color. Can you make the lower first payout the better choice in just that game?

#reinforcement-learning #bandits #context #l3

### Q122

A headline gets one extra click today. It may also discourage readers from returning tomorrow. How would you estimate the drop in return visits that would cancel the gain?

#reinforcement-learning #bandits #context #l4

## Qset 18 · A fair comparison

### Q123

At the start of a run, you draw a mean payout for each machine. Each play adds fresh random noise to that mean. Which quantities stay fixed for the whole run?

#reinforcement-learning #experiments #measurement #l0

### Q126

You test two programs for 1,000 turns per run. One gets ten new machines each run. The other keeps the same ten. How would you change the test to compare the programs on equal terms?

#reinforcement-learning #experiments #measurement #l3

### Q127

You try 50 settings and publish the highest score. Why might the same setting score less next time even if the task stays the same?

#reinforcement-learning #experiments #measurement #l1

### Q130

A beats B by 3%. The team tried 100 settings for A and only 5 for B. What new test would convince you that A is better, and what result would leave you unsure?

#reinforcement-learning #experiments #measurement #l4

## Qset 19 · When the winner changes

### Q124

You pick the best machine more often than I do. How could I still earn more on average per turn, even in the long run?

#reinforcement-learning #experiments #measurement #l1

### Q125

Three machines pay 10, 9 and 0 on average. Sam picks the best 80% of the time and the worst otherwise. Lee picks the best 60% of the time and the middle one otherwise. Who earns more on average?

#reinforcement-learning #experiments #measurement #l2

### Q128

A averages 2 points per turn for 100 turns, then 0.8 for the next 900. B averages 1 in both periods. Who leads in total points at turns 100 and 1,000?

#reinforcement-learning #experiments #measurement #l2

### Q129

Machine payouts change over time. A program wins overall but loses in the second half. How could you tell a lucky start from a failure to adapt?

#reinforcement-learning #experiments #measurement #l3

## Qset 20 · Who controls what?

### Q131

A robot sees a parcel and selects a chute. It gets a score and sees the next parcel. Which signals does the robot send, and which does it receive?

#reinforcement-learning #state #markov-property #l0

### Q133

A robot sees a red parcel, sends it left, earns 2 points and sees a blue parcel. How would you record this step as (state, action, reward, next state)?

#reinforcement-learning #state #markov-property #l2

### Q132

A delivery robot used to set its wheel speeds. Now it chooses a destination. Where does the steering system fit in each case, and how long does one decision last?

#reinforcement-learning #state #markov-property #l1

### Q134

One elevator controller chooses a floor. Another sends commands to the motor. How could counting decisions instead of seconds change which controller looks faster? Use the same trip for both.

#reinforcement-learning #state #markov-property #l3

## Qset 21 · What the state leaves out

### Q135

A robot takes two different routes to the same displayed state. It makes the same move in both cases. For the state to be Markov, what must match about the next state and reward?

#reinforcement-learning #state #markov-property #l1

### Q136

A light flashed red or green. The door now looks the same either way. It opens when you push only if the light was green. What one bit of information would let you predict the result?

#reinforcement-learning #state #markov-property #l2

### Q138

A robot trained in identical corridors turns left, then right, then left again. That pattern always worked in training. How would you test whether it knows where it is?

#reinforcement-learning #state #markov-property #l4

### Q137

A model predicts rewards better when it can see yesterday’s state. How would you rule out luck, a weak model or too few examples of some actions?

#reinforcement-learning #state #markov-property #l3

## Qset 22 · Destinations and rewards

### Q139

In a Markov decision process, a table lists the probability of each pair of next state and reward. Which two inputs do you hold fixed when you check that the probabilities add to 1?

#reinforcement-learning #dynamics #probability #l0

### Q140

A robot turns right once and reaches the goal. What two different rules could explain that trip but predict different results next time?

#reinforcement-learning #dynamics #probability #l1

### Q141

A robot makes 10 trips. On trips to B, it earns 2 points three times and loses 1 point twice. The five trips to C earn nothing. What is the average reward per trip for all 10 trips and for trips to B alone?

#reinforcement-learning #dynamics #probability #l2

### Q143

A robot earns 0 points on average when it reaches B. It can never reach C. Why would it be misleading to record an average of 0 for both destinations?

#reinforcement-learning #dynamics #probability #l1

## Qset 23 · What an average can hide

### Q142

A robot searches for cans. In 70% of searches its battery stays low and it earns 2 points on average. Otherwise it gets a recharge and loses 3 points. Can you give two different payout rules that fit?

#reinforcement-learning #dynamics #probability #l3

### Q144

A robot reaches B or C with equal chances. B pays 2 and C pays 0. You swap the rewards. How does the swap affect the average for each destination and the average for all trips?

#reinforcement-learning #dynamics #probability #l2

### Q145

Two moves have the same mean reward and the same chances of reaching each state. For a fixed V, what must match: E[reward + 0.9V(next state)], the chance of a loss, or both?

#reinforcement-learning #dynamics #probability #l3

### Q146

You know how often each reward occurs today and how often each state occurs tomorrow. You do not know which go together. Tomorrow’s reward depends on its state. How would you bound the risk of a loss over both days?

#reinforcement-learning #dynamics #probability #l4

## Qset 24 · Winning or scoring points?

### Q147

A runner wants first place. A win pays 10 points. The coach says to stay in the inside lane. Which part is the goal, which is the reward and which is a tactic?

#reinforcement-learning #rewards #incentives #l0

### Q148

You give a chess program a point for each piece it takes. Why might it start losing more games?

#reinforcement-learning #rewards #incentives #l1

### Q154

A robot gets a bonus each time it moves closer to the exit. It earns more points but finishes fewer mazes. How would you tell temporary exploration from a lasting incentive to stay in the maze?

#reinforcement-learning #rewards #incentives #l4

### Q150

Every path leads out of a maze. The only reward is 1 point at the exit. There is no discount. What two changes could encourage a faster exit? Give a drawback of each.

#reinforcement-learning #rewards #incentives #l3

## Qset 25 · Paying for each step

### Q149

A robot has three turns. Each lap takes one turn and earns 2 points. Exiting earns 5 and ends the game. There is no discount. How do these plans rank: exit now, take three laps, or take two laps then exit?

#reinforcement-learning #rewards #incentives #l2

### Q151

You add 1 point per step. Why does it matter whether all trips last ten steps or the player chooses when to stop?

#reinforcement-learning #rewards #incentives #l1

### Q152

Route A pays 3 and ends. Route B pays 0, then 2, and ends. There is no discount. Which route pays more before and after you add 2 to every step, including the zero?

#reinforcement-learning #rewards #incentives #l2

### Q153

Rewards are bounded and continue forever. The discount factor satisfies 0 ≤ γ < 1. Why does adding a fixed amount to every reward preserve the ranking of policies? Find the step that can fail when payments stop at the exit.

#reinforcement-learning #rewards #incentives #l3

## Qset 26 · Rewards over time

### Q155

A move at time t earns reward Rₜ₊₁. Which reward gets full weight in the return from t, and what remains after the task ends?

#reinforcement-learning #returns #discounting #l0

### Q156

You lose 1 point when the game ends. Every earlier move earns 0 points. How does changing the discount factor from 1 to 0.9 affect the value of lasting longer?

#reinforcement-learning #returns #discounting #l1

### Q157

A game pays 2, −4 and 8, then ends. The discount factor is ½. What return remains before each move and after the last one? Check your starting value by adding the discounted rewards.

#reinforcement-learning #returns #discounting #l2

### Q158

You lose 2 points now and gain 3 at every later step forever. The discount factor is γ. What is the return? Derive it from a finite sum and check γ = 0 and γ = 1.

#reinforcement-learning #returns #discounting #l3

## Qset 27 · Did the task end or the recording stop?

### Q160

A move earns 1 point. You stay in S 60% of the time and finish in T otherwise. After that, T pays nothing. What transition rows for S and T let you continue the calculation after the game ends?

#reinforcement-learning #returns #discounting #l2

### Q159

A game ends. You can append zeros to its reward history or start counting rewards from a new game. Why can these choices give different returns?

#reinforcement-learning #returns #discounting #l1

### Q161

The recording stops after two rewards of 1. The task continues. Each later reward lies between 0 and 1. With a discount factor of 0.9, how much of the starting return could the recording omit?

#reinforcement-learning #returns #discounting #l3

### Q162

Two recordings stop after n steps. Later rewards lie between 0 and 1. Both use the same discount factor 0 < γ < 1. What test would tell you whether the missing rewards could reverse the lead?

#reinforcement-learning #returns #discounting #l4

## Qset 28 · Who picks the first move?

### Q163

A player follows policy π. In qπ(s,a), which move do you specify that you leave open in vπ(s)?

#reinforcement-learning #policy #value #l0

### Q167

Two players must make the same opening move. They play by the same rules. Why might that move be worth more to one player?

#reinforcement-learning #policy #value #l1

### Q165

Your policy picks A 25% of the time and B otherwise. The expected return is 8 after A and −4 after B. How does the starting value change if you force A once, then follow the policy?

#reinforcement-learning #policy #value #l2

### Q168

You choose A one third of the time and B otherwise. A pays 6 or 0 with equal chances. B pays 2. What can you calculate from these facts: the expected next reward, the expected return, or both?

#reinforcement-learning #policy #value #l2

## Qset 29 · What can you infer from past games?

### Q164

Two games start in the same state. The player uses the same policy but earns different totals. How can the starting state still have one value?

#reinforcement-learning #policy #value #l1

### Q166

A policy chooses among a finite set of moves. When does its weighted average of the move values equal the largest value? Prove the condition works both ways, including ties.

#reinforcement-learning #policy #value #l3

### Q169

Your records show that the player never tried B in one particular room. Can you describe two games that fit every record but give B different values in that room?

#reinforcement-learning #policy #value #l3

### Q170

A network predicts returns more accurately on average. The player now makes worse moves. How would you tell errors in rare positions from small errors when two moves are nearly tied?

#reinforcement-learning #policy #value #l4

## Qset 30 · Checking a value prediction

### Q171

A player picks a move at random. The world then draws a reward and a new state. Which two probability distributions do you need to predict the return?

#reinforcement-learning #bellman-equations #value #l0

### Q172

You choose the first move for a player. The player follows a policy from then on. Where does that policy enter your estimate of the first move’s value?

#reinforcement-learning #bellman-equations #value #l1

### Q173

A move reaches B and earns 2 with probability ¼. Otherwise it reaches C and earns 0. B is worth 4 and C is worth −2. What is the move worth at a discount of ½? Check by averaging in a different order.

#reinforcement-learning #bellman-equations #value #l2

### Q174

In a finite Markov decision process, take action a in state s. Then follow policy π. How do you write qπ(s,a) in terms of the next action values? Show which probabilities you multiply.

#reinforcement-learning #bellman-equations #value #l3

### Q176

At S, flip a fair coin. Heads pays 1 and you play again. Tails ends the game for 0. Use a discount factor of ½. Is S worth 1? Check one step, then find the exact value.

#reinforcement-learning #bellman-equations #value #l2

### Q175

You round a value table to one decimal place. A prediction made from that table misses the displayed value by 0.03. What would you check before looking for a bug?

#reinforcement-learning #bellman-equations #value #l1

### Q177

In a finite Markov process, each estimate differs from its one-step prediction by at most ε. Use the same estimates for the predictions, with discount 0 ≤ γ < 1. How far can the worst estimate be from the true value? Prove your bound.

#reinforcement-learning #bellman-equations #value #l3

### Q178

A value table passes nearly every one-step check on the states you visit. Its starting value is far off. How would you test three possible causes: missed states, random noise and a discount near 1?

#reinforcement-learning #bellman-equations #value #l4

## Qset 31 · When moves tie

### Q179

In a finite discounted decision problem, what does the star in v∗ or q∗ mean?

#reinforcement-learning #optimality #planning #l0

### Q181

The optimal action values are 4, 4 and 1. You play optimally after the first move. Which mixtures of first moves give you the best possible return?

#reinforcement-learning #optimality #planning #l2

### Q183

Each golf stroke costs a point. You must use a putter for your first shot. When would that rule change the best score you can expect from this spot?

#reinforcement-learning #optimality #planning #l1

### Q182

A pays 2 now and ends. B pays 0 now and 1 every step after that, forever. As the discount factor rises from 0 toward 1, when does each move win or tie?

#reinforcement-learning #optimality #planning #l3

## Qset 32 · Is it worth looking ahead?

### Q180

You know the optimal value of every state but have no map. What could a table of optimal action values tell you about your next move?

#reinforcement-learning #optimality #planning #l1

### Q184

A earns 1 and leads to a state worth 4. B earns 0 and leads to a state worth 10 or 0 with equal chances. The discount factor is 0.8. Which move should you choose before you see the result?

#reinforcement-learning #optimality #planning #l2

### Q185

A robot’s battery is low. Waiting earns 1 and leaves it low. Recharging earns 0 and fills it. Searching gives (4, low) with probability p and (−3, full) otherwise. With a discount factor of 0.9, what is the optimal value equation for low charge?

#reinforcement-learning #optimality #planning #l3

### Q186

A chess program wins more games after three changes. It gets move suggestions, rates the final positions differently and examines twice as many positions. How would you test which changes help alone and which help only together?

#reinforcement-learning #optimality #planning #l4

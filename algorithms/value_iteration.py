# value iteration 
import numpy as np
from environment.config import *
from environment import grid_world
# in value iteration we find the action which gives us the best expected value 
# init the dp with default values 

def value_teration(history,get_transition):
    dp = np.zeros((GRID_ROWS,GRID_COLS))
    vi_optimal_policy=np.zeros((GRID_ROWS,GRID_COLS),dtype=int)
    gamma=0.9
    theta=10e-6
    n=1
    while 1:
        delta =0
        for row in range(GRID_ROWS):
            for col in range(GRID_COLS):
                state=(row,col)
                if state in OBSTACLES or state== GOAL_STATE:
                    continue
                old_value=dp[row,col]
                action_values=[]
                for action in ACTIONS: # for all the available actions
                    next_state,reward,terminated=get_transition( 
                        state,action
                    ) 
                    next_row,next_col=next_state
                    value=reward+gamma*dp[next_row,next_col] # here we are takeing the future reward form dp table
                    if terminated:
                        value=reward
                    action_values.append(value)
                dp[row,col]=max(action_values)
                vi_optimal_policy[row][col]=np.argmax(np.array(action_values)) # actions are also stored as 0 ,1,2,3 than the values
                #  are stored in the order of actions so max value also aligns with the action index which is in turn the action 
                
                delta=max(delta,abs(old_value-dp[row,col]))
        history.append({"dp":dp,"policy":vi_optimal_policy})
        n+=1
        print(f"iteration {n} completed, reward:{dp[GOAL_STATE]}")
        if delta<theta:
            print("policy found terminating !")
            break
    return dp,vi_optimal_policy


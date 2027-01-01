import pygame
from environment.grid_world import GridWorld
from environment.config import *
# lets import the first algorithm value iteration 
from algorithms import value_iteration
import threading
def iterate_solution(policy,state):
    return policy[state[0],state[1]]
def main():
    env=GridWorld()
    running=True
    terminated=False
    has_policy=False
    while running:
        env.render()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            elif event.type == pygame.KEYDOWN:
                action = None
                if event.key == pygame.K_UP:
                    action = UP

                elif event.key == pygame.K_DOWN:
                    action = DOWN

                elif event.key == pygame.K_LEFT:
                    action = LEFT

                elif event.key == pygame.K_RIGHT:
                    action = RIGHT

                elif event.key == pygame.K_r:

                    env.reset()
                    terminated = False
                    continue
                elif event.key == pygame.K_i:
                    history=[]
                    dp,policy=value_iteration.value_teration(history,env.get_transition)
                    print(policy)
                    has_policy=True


                elif event.key==pygame.K_n:
                    if(has_policy):
                        state=env.return_state()
                        action=policy[state[0]][state[1]] #type:ignore
                    else:
                        print("there is no policy")
                    
                    
                else:
                    continue

                if not terminated and action:

                    state, reward, terminated = env.step(action) #type:ignore

                    print(
                        f"State: {state}, "
                        f"Reward: {reward}, "
                        f"Terminated: {terminated}"
                    )
        

    env.close()


if __name__ == "__main__":

    main()  

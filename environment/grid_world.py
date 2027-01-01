import pygame

from environment.config import *


class GridWorld:

    def __init__(self):

        self.agent_position = START_STATE

        self.reset()

        pygame.init()

        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )

        pygame.display.set_caption("GridWorld RL")

        self.clock = pygame.time.Clock()


    def reset(self):

        self.agent_position = START_STATE

        return self.agent_position


    def get_valid_actions(self):

        return ACTIONS


    def step(self, action): # takes an action in a particular state and returns new state , reward , terminated

        row, col = self.agent_position
        new_row = row
        new_col = col
        # Apply action
        if action == UP:
            new_row -= 1
        elif action == DOWN:
            new_row += 1
        elif action == LEFT:
            new_col -= 1
        elif action == RIGHT:
            new_col += 1

        # Check grid boundaries
        if (
            new_row < 0 or
            new_row >= GRID_ROWS or
            new_col < 0 or
            new_col >= GRID_COLS
        ):
            return self.agent_position, STEP_REWARD, False

        # Check obstacles
        if (new_row, new_col) in OBSTACLES:
            return self.agent_position, OBSTACLE_REWARD, False

        # Update agent position
        self.agent_position = (new_row, new_col)

        # Check goal
        if self.agent_position == GOAL_STATE:

            return self.agent_position, GOAL_REWARD, True

        return self.agent_position, STEP_REWARD, False


    def render(self):

        self.screen.fill(WHITE)

        # Draw grid
        for row in range(GRID_ROWS):

            for col in range(GRID_COLS):

                rect = pygame.Rect(
                    col * CELL_SIZE,
                    row * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                pygame.draw.rect(
                    self.screen,
                    GRAY,
                    rect,
                    1
                )

                # Draw obstacles
                if (row, col) in OBSTACLES:

                    pygame.draw.rect(
                        self.screen,
                        BLACK,
                        rect
                    )

                # Draw goal
                elif (row, col) == GOAL_STATE:

                    pygame.draw.rect(
                        self.screen,
                        GREEN,
                        rect
                    )

                # Draw agent
                elif (row, col) == self.agent_position:

                    pygame.draw.circle(
                        self.screen,
                        BLUE,
                        rect.center,
                        CELL_SIZE // 3
                    )

        pygame.display.flip()

        self.clock.tick(FPS)

    def get_transition(self,state,action):
        row, col = state
        new_row = row
        new_col = col
        # Apply action
        if action == UP:
            new_row -= 1
        elif action == DOWN:
            new_row += 1
        elif action == LEFT:
            new_col -= 1
        elif action == RIGHT:
            new_col += 1
        # Boundary collision
        if (
            new_row < 0 or
            new_row >= GRID_ROWS or
            new_col < 0 or
            new_col >= GRID_COLS
        ):
            return state, STEP_REWARD, False

        next_state = (new_row, new_col)

        # Obstacle collision
        if next_state in OBSTACLES:
            return state, OBSTACLE_REWARD, False

        # Goal reached
        if next_state == GOAL_STATE:
            return next_state, GOAL_REWARD, True

        return next_state, STEP_REWARD, False




    def return_state(self):
        return self.agent_position
    def close(self):

        pygame.quit()
    
# Grid configuration
GRID_ROWS = 5
GRID_COLS = 5

CELL_SIZE = 100

WINDOW_WIDTH = GRID_COLS * CELL_SIZE
WINDOW_HEIGHT = GRID_ROWS * CELL_SIZE

FPS = 60

# Environment states (row, column)
START_STATE = (0, 0)
GOAL_STATE = (4, 4)

OBSTACLES = [
    (1, 1),
    (1, 0),
    (1, 3),
    (2, 3),
    (3, 1)
]

# Actions
UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3

ACTIONS = [UP, DOWN, LEFT, RIGHT]

# Rewards
STEP_REWARD = -1
OBSTACLE_REWARD = -5
GOAL_REWARD = 10

# Colors (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
BLUE = (50, 120, 220)
GREEN = (50, 200, 100)
RED = (220, 60, 60)
# NES-accurate physics constants from SMB disassembly
# All values in pixels-per-frame at 60fps

# Horizontal movement
MAX_WALK_SPEED = 1.5
MAX_RUN_SPEED = 2.5
MAX_SPRINT_SPEED = 3.5
WALK_ACCELERATION = 0.0546875
STOP_DECELERATION = 0.0546875
SKID_DECELERATION = 0.125

# Vertical movement
JUMP_VELOCITY_SLOW = -3.4375
JUMP_VELOCITY_FAST = -3.9375
MAX_FALL_SPEED = 4.3125

# Gravity
GRAVITY_LOW = 0.0625      # While A held and velocity < -2
GRAVITY_HIGH = 0.3125     # Normal / A released / velocity >= -2

# Thresholds
JUMP_GRAVITY_THRESHOLD = -2.0

# Tile / Grid
TILE_SIZE = 16

# Timing
PHYSICS_STEP = 1.0 / 60.0
ACCUMULATOR_CAP = 0.1

# Scoring
SCORE_VALUES = {100, 200, 400, 800, 1000, 2000, 4000, 5000, 8000}

# Coins
COINS_PER_EXTRA_LIFE = 100

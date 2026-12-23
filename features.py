import numpy as np
from check import checkboard
# from bomberman import Bomberman  # Moved inside function to avoid circular import
import algo_A_star

def extract_features():
    from bomberman import Bomberman  # Import here to avoid circular dependency
    """
    Extract 50-dimensional feature vector for neural network input.
    
    Features:
    - 25: 5x5 local grid around bomberman (encoded values)
    - 2: Bomberman position (normalized 0-1)
    - 1: Closest enemy distance (normalized)
    - 1: Enemy count (normalized)
    - 4: Available moves (binary: can move up/down/left/right)
    - 1: Has bomb nearby (within 2 steps)
    - 16: Padding zeros (to reach 50)
    
    Encoding for grid cells:
    - empty: 0
    - wall: 1
    - brick: 0.5
    - enemy: -1
    - bomb: -0.5
    - explosion: -2
    - out of bounds: 1 (treated as wall)
    """
    features = []
    
    # Bomberman position
    center_x, center_y = Bomberman.bombera, Bomberman.bomberb
    
    # 1. Local 5x5 grid (25 features)
    for dy in range(-2, 3):  # -2 to +2
        for dx in range(-2, 3):
            x, y = center_x + dx, center_y + dy
            
            if 0 <= x < 19 and 0 <= y < 19:
                cell = checkboard(None, alpha=x, beta=y)
                
                if cell == 'empty':
                    val = 0.0
                elif cell == 'wall':
                    val = 1.0
                elif cell == 'brick':
                    val = 0.5
                elif cell == 'enemy':
                    val = -1.0
                elif cell == 'bomb':
                    val = -0.5
                elif cell == 'explosion':
                    val = -2.0
                else:
                    val = 0.0  # default
            else:
                val = 1.0  # out of bounds = wall
            
            features.append(val)
    
    # 2. Bomberman position normalized (2 features)
    features.append(center_x / 18.0)  # 0-18 -> 0-1
    features.append(center_y / 18.0)
    
    # 3. Closest enemy distance (1 feature)
    targets = algo_A_star.find_all_targets()
    if targets:
        closest_dist = min(abs(center_x - tx) + abs(center_y - ty) for tx, ty in targets)
        features.append(closest_dist / 36.0)  # Max Manhattan distance ~36
    else:
        features.append(1.0)  # No enemies = max distance
    
    # 4. Enemy count (1 feature)
    features.append(len(targets) / 4.0)  # Normalize, assume max 4 enemies
    
    # 5. Available moves (4 features: up, down, left, right)
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
    for dx, dy in directions:
        nx, ny = center_x + dx, center_y + dy
        if 0 <= nx < 19 and 0 <= ny < 19 and checkboard(None, alpha=nx, beta=ny) == 'empty':
            features.append(1.0)  # Can move
        else:
            features.append(0.0)  # Cannot move
    
    # 6. Has bomb nearby (within 2 Manhattan steps) (1 feature)
    has_bomb_near = 0.0
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            if abs(dx) + abs(dy) <= 2 and (dx, dy) != (0, 0):
                nx, ny = center_x + dx, center_y + dy
                if 0 <= nx < 19 and 0 <= ny < 19 and checkboard(None, alpha=nx, beta=ny) == 'bomb':
                    has_bomb_near = 1.0
                    break
    features.append(has_bomb_near)
    
    
    return np.array(features[:34], dtype=np.float32)
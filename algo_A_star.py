
from check import checkboard
from queue import PriorityQueue

def find_all_targets():
    targets = []
    for i in range(0, 19):
        for j in range(0, 19):
            if checkboard(None, alpha=i, beta=j) == 'enemy':
                targets.append((i, j))
    return targets

def find_closest_target(targets, bomberman_pos):
    closest_target = None
    min_distance = float('inf')
    
    for target in targets:
        distance = abs(target[0] - bomberman_pos[0]) + abs(target[1] - bomberman_pos[1])
        if distance < min_distance:
            min_distance = distance
            closest_target = target
            
    return closest_target

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def get_neighbors(bomberman_pos, goal=None):
    neighbors = []
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    for direction in directions:
        neighbor = (bomberman_pos[0] + direction[0], bomberman_pos[1] + direction[1])
        cell_type = checkboard(None, alpha=neighbor[0], beta=neighbor[1])
        # Allow empty cells OR the goal position (even if it's an enemy)
        if cell_type == 'empty' or (goal and neighbor == goal):
            neighbors.append(neighbor)
    
    return neighbors

def reconstruct_path(came_from, current):
    total_path = []
    while current is not None:
        total_path.append(current)
        current = came_from.get(current)
    return total_path[::-1]

def a_star_search(start, goal):
    frontier = PriorityQueue()
    frontier.put((0, 0, start))  # (priority, counter, position)
    came_from = dict()
    cost_so_far = dict()
    came_from[start] = None
    cost_so_far[start] = 0
    closed_set = set()  # Track expanded nodes
    counter = 0  # Tie-breaker for priority queue
    
    # print(f"DEBUG: Starting A* from {start} to {goal}")
    # print(f"DEBUG: Goal check: {checkboard(None, alpha=goal[0], beta=goal[1])}")
    
    iterations = 0
    while not frontier.empty():
        iterations += 1
        _, _, current = frontier.get()
        
        # Skip if already processed
        if current in closed_set:
            continue
        
        closed_set.add(current)
        neighbors = get_neighbors(current, goal=goal)
        # print(f"DEBUG: Iteration {iterations}, Current: {current}, Neighbors: {neighbors}")

        if current == goal:
            # print(f"DEBUG: Goal found in {iterations} iterations!")
            return reconstruct_path(came_from, current)
        
        for neighbor in neighbors:
            if neighbor in closed_set:
                continue
                
            new_cost = cost_so_far[current] + 1
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + heuristic(goal, neighbor)
                counter += 1
                frontier.put((priority, counter, neighbor))
                came_from[neighbor] = current
    
def find_bomb_position_for_trapped_target(bomberman_pos, target):
    """
    When a target is trapped behind bricks, find a position to plant a bomb
    that would break the bricks blocking the path to the target.
    """
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    candidate_positions = []
    
    # Find all bricks adjacent to the target
    for direction in directions:
        brick_pos = (target[0] + direction[0], target[1] + direction[1])
        if checkboard(None, alpha=brick_pos[0], beta=brick_pos[1]) == 'brick' or checkboard(None, alpha=brick_pos[0], beta=brick_pos[1]) == 'wall':
            # Find empty positions adjacent to this brick (where bomberman can stand to bomb)
            for dir2 in directions:
                bomb_pos = (brick_pos[0] + dir2[0], brick_pos[1] + dir2[1])
                if ((checkboard(None, alpha=bomb_pos[0], beta=bomb_pos[1]) == 'empty' or checkboard(None, alpha=bomb_pos[0], beta=bomb_pos[1]) == 'bomberman') and 
                    bomb_pos != target):  # Don't bomb where the target is
                    candidate_positions.append(bomb_pos)
    
    if not candidate_positions:
        return None
    
    # Find the closest reachable candidate position
    closest_pos = None
    min_distance = float('inf')
    for pos in candidate_positions:
        path = a_star_search(bomberman_pos, pos)
        if path:
            distance = len(path) - 1  # Number of moves
            if distance < min_distance:
                min_distance = distance
                closest_pos = pos
    
    return closest_pos
  
    





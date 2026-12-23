import torch
import torch.nn as nn
import numpy as np
from collections import defaultdict

class BombermanAgent(nn.Module):
    def __init__(self, input_size=50, output_size=6):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, 128),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, output_size)
        )

    def forward(self, x):
        return self.network(x)

def load_model(model_path):
    model = BombermanAgent()
    model.load_state_dict(torch.load(model_path))
    model.eval()
    return model

def evaluate_agent(agent, num_games=100, max_steps=1000):
    """
    Evaluate an agent over multiple games.
    Returns: dict with average metrics
    """
    results = defaultdict(list)

    for game in range(num_games):
        # Reset game
        reset_game()
        game_stats = {
            'score': 0,
            'enemies_killed': 0,
            'steps_survived': 0,
            'died': False,
            'bombs_planted': 0
        }

        for step in range(max_steps):
            # Get state
            state = extract_features()

            # Get action
            if isinstance(agent, str) and agent == 'astar':
                action = get_astar_action()
            else:  # Neural network
                state_tensor = torch.tensor(state, dtype=torch.float32).unsqueeze(0)
                with torch.no_grad():
                    logits = agent(state_tensor)
                    action = torch.argmax(logits).item()

            # Execute action
            execute_action(action)
            game_stats['steps_survived'] += 1

            # Update stats
            if action == 4:  # Plant bomb
                game_stats['bombs_planted'] += 1

            # Check game state
            if enemy_killed():
                game_stats['enemies_killed'] += 1
                game_stats['score'] += 100

            if bomberman_died():
                game_stats['died'] = True
                break

            game_step()

        # Record final score
        game_stats['score'] += game_stats['enemies_killed'] * 100
        game_stats['score'] -= game_stats['bombs_planted'] * 5  # Penalty for wasted bombs

        for key, value in game_stats.items():
            results[key].append(value)

    # Calculate averages
    summary = {}
    for key, values in results.items():
        summary[f'avg_{key}'] = np.mean(values)
        summary[f'std_{key}'] = np.std(values)

    return summary

def compare_agents(astar_results, nn_results):
    """Compare two sets of results"""
    print("=== AGENT COMPARISON ===")
    print(f"{'Metric':<20} {'A*':<10} {'NN':<10} {'Winner'}")
    print("-" * 60)

    metrics = ['avg_score', 'avg_enemies_killed', 'avg_steps_survived', 'avg_died']

    for metric in metrics:
        astar_val = astar_results[metric]
        nn_val = nn_results[metric]

        if metric == 'avg_died':
            winner = 'A*' if astar_val < nn_val else 'NN'  # Lower death rate is better
        else:
            winner = 'A*' if astar_val > nn_val else 'NN'  # Higher is better

        print(f"{metric:<20} {astar_val:<10.2f} {nn_val:<10.2f} {winner}")

    # Statistical significance (simple t-test approximation)
    print("\n=== STATISTICAL SIGNIFICANCE ===")
    for metric in ['avg_score', 'avg_enemies_killed']:
        astar_scores = astar_results[metric.replace('avg_', '') + 's']  # Assuming we store lists
        nn_scores = nn_results[metric.replace('avg_', '') + 's']

        # Simple difference check
        diff = np.mean(nn_scores) - np.mean(astar_scores)
        std_diff = np.sqrt(np.var(nn_scores)/len(nn_scores) + np.var(astar_scores)/len(astar_scores))

        if abs(diff) > 2 * std_diff:  # 95% confidence
            print(f"{metric}: NN is significantly {'better' if diff > 0 else 'worse'} than A*")
        else:
            print(f"{metric}: No significant difference")

if __name__ == "__main__":
    # Load trained model
    nn_agent = load_model('phase2_model.pth')

    # Evaluate A*
    print("Evaluating A* agent...")
    astar_results = evaluate_agent('astar', num_games=50)

    # Evaluate Neural Network
    print("Evaluating Neural Network agent...")
    nn_results = evaluate_agent(nn_agent, num_games=50)

    # Compare
    compare_agents(astar_results, nn_results)
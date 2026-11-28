class AlphaBetaPruning:

    def __init__(self, game_tree):
        self.game_tree = game_tree

    def alpha_beta(self, node, depth, isMax, alpha, beta):

        # Check leaf node
        if isinstance(node, int):
            return node

        # Maximizing Player
        if isMax:
            bestVal = float('-inf')

            for child in node:

                value = self.alpha_beta(
                    child, depth + 1, False, alpha, beta
                )

                bestVal = max(bestVal, value)

                alpha = max(alpha, bestVal)

                # Alpha-Beta Pruning
                if beta <= alpha:
                    break

            return bestVal

        # Minimizing Player
        else:
            bestVal = float('inf')

            for child in node:

                value = self.alpha_beta(
                    child, depth + 1, True, alpha, beta
                )

                bestVal = min(bestVal, value)

                beta = min(beta, bestVal)

                # Alpha-Beta Pruning
                if beta <= alpha:
                    break

            return bestVal


# Game Tree
tree = [
    [[3, 5], [6, 9]],
    [[1, 2], [0, -1]]
]

# Create Object
game = AlphaBetaPruning(tree)

# Initial Alpha and Beta
alpha = float('-inf')
beta = float('inf')

# Initial Call
result = game.alpha_beta(
    game.game_tree, 0, True, alpha, beta
)

print("Optimal Value:", result)
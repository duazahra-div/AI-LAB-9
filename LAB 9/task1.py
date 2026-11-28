class Minimax:

    def __init__(self, game_tree):
        self.game_tree = game_tree

    def minimax(self, node, depth, isMax):

        # Check terminal node
        if depth == 0 or isinstance(node, int):
            return node

        # Maximizing Player
        if isMax:
            maxEva = float('-inf')

            for child in node:
                eva = self.minimax(child, depth - 1, False)
                maxEva = max(maxEva, eva)

            return maxEva

        # Minimizing Player
        else:
            minEva = float('inf')

            for child in node:
                eva = self.minimax(child, depth - 1, True)
                minEva = min(minEva, eva)

            return minEva


# Game Tree
tree = [
    [
        [-1, 4], [2, 6]
    ],
    [
    [-3, -5], [0, 7]
    ]
]

# Create Object
game = Minimax(tree)

# Initial Call
result = game.minimax(game.game_tree, 3, True)

print("Optimal Value:", result)
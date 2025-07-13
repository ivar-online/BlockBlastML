from main import Vec2
from main import board, blockChoiceArray


def get_all_possible_moves(board, block_choice_array):
    """
    Returns a dict with keys 'block1', 'block2', 'block3'.
    Each value is a list of possible moves for that block.
    Each move is a list of (x, y) tuples representing the board indices the block would occupy.
    """
    moves_dict = {}
    for idx, block_drag in enumerate(block_choice_array):
        block = block_drag.blockObject
        moves = []
        for y in range(board.dim.y - block.height + 1):
            for x in range(board.dim.x - block.width + 1):
                pos = Vec2(x, y)
                if board.canPlaceBlock(block, pos):
                    occupied = []
                    for dy, row in enumerate(block.blockShape):
                        for dx, cell in enumerate(row):
                            if cell:
                                occupied.append((x + dx, y + dy))
                    moves.append(tuple(occupied))
        moves_dict[f"block{idx + 1}"] = moves
    print(f"Possible moves for each block: {moves_dict}")
    return moves_dict


get_all_possible_moves(board, blockChoiceArray)  # Example usage:

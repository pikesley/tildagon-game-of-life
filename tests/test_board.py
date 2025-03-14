from lib.board import Board


def test_from_pattern():
    """Test."""
    board = Board.from_pattern(resolution=3, pattern="glider")

    assert [cell.state for cell in board.flattened()] == [0, 0, 1, 1, 0, 1, 0, 1, 1]


def test_centered_from_pattern():
    """Test."""
    board = Board.from_pattern(resolution=9, pattern="glider")

    assert [cell.state for cell in board.cells[0]] == [0, 0, 0, 0, 0, 0, 0, 0, 0]
    assert [cell.state for cell in board.cells[3]] == [0, 0, 0, 0, 0, 1, 0, 0, 0]
    assert [cell.state for cell in board.cells[5]] == [0, 0, 0, 0, 1, 1, 0, 0, 0]

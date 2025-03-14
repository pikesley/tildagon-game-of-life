from lib.board import Board


def test_neighbour_finding():
    """Test."""
    board = Board(resolution=3)
    target_cell = board.get_cell(1, 1)

    assert target_cell.name == "(1, 1)"
    assert [cell.name for cell in target_cell.neighbours(board)] == [
        "(0, 0)",
        "(0, 1)",
        "(0, 2)",
        "(1, 0)",
        "(1, 2)",
        "(2, 0)",
        "(2, 1)",
        "(2, 2)",
    ]


def test_neighbour_finding_at_edge():
    """Test."""
    board = Board(resolution=5)
    target_cell = board.get_cell(0, 2)

    assert target_cell.name == "(0, 2)"
    assert [cell.name for cell in target_cell.neighbours(board)] == [
        "(4, 1)",
        "(4, 2)",
        "(4, 3)",
        "(0, 1)",
        "(0, 3)",
        "(1, 1)",
        "(1, 2)",
        "(1, 3)",
    ]


def test_neighbour_summing():
    """Test."""
    board = Board(resolution=3)
    board.set_cell(0, 0, 1)
    board.set_cell(1, 0, 1)

    target_cell = board.get_cell(1, 1)
    assert target_cell.neighbour_sum(board) == 2

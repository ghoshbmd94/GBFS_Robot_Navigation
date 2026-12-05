"""PS07 - Intelligent Robot Navigation using Greedy Best-First Search."""

import re
import sys
from heapq import heappop, heappush
from pathlib import Path
from typing import Dict, Iterable, List, NamedTuple, Optional, Set, Tuple, Union


Position = Tuple[int, int]
ParsedInput = Tuple[int, int, Position, Position, Set[Position]]

_COORDINATE = re.compile(r"\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)")
_FIELDS = ("Grid Size", "Start", "Goal", "Obstacles")


class InputFormatError(ValueError):
    """Raised when the input file does not follow the required format."""


def parse_input(file_path: Union[str, Path]) -> List[ParsedInput]:
    """Read the test cases from the input file."""
    path = Path(file_path)
    try:
        raw_lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        raise InputFormatError(
            "Cannot read input file '{}': {}".format(path, exc)
        ) from exc

    blocks = []
    current_block = []
    for line_number, raw_line in enumerate(raw_lines, start=1):
        text = raw_line.strip()
        if not text:
            if current_block:
                blocks.append(current_block)
                current_block = []
        elif not text.startswith("#"):
            current_block.append((line_number, text))

    if current_block:
        blocks.append(current_block)
    if not blocks:
        raise InputFormatError("Input file contains no test cases.")

    test_cases = []
    for case_number, block in enumerate(blocks, start=1):
        fields = {}
        for index, expected_field in enumerate(_FIELDS):
            if index >= len(block):
                raise InputFormatError(
                    "Test case {}: missing required field '{}'.".format(
                        case_number, expected_field
                    )
                )

            line_number, text = block[index]
            if ":" not in text:
                raise InputFormatError(
                    "Line {}: expected a field name followed by ':'.".format(
                        line_number
                    )
                )

            field, value = text.split(":", 1)
            if field.strip().casefold() != expected_field.casefold():
                raise InputFormatError(
                    "Line {}: expected '{}', found '{}'.".format(
                        line_number, expected_field, field.strip()
                    )
                )
            fields[expected_field] = (line_number, value.strip())

        if len(block) > len(_FIELDS):
            line_number, text = block[len(_FIELDS)]
            field = text.split(":", 1)[0].strip()
            raise InputFormatError(
                "Line {}: unexpected extra field '{}'.".format(
                    line_number, field
                )
            )

        coordinates = {}
        for field in _FIELDS[:3]:
            line_number, value = fields[field]
            parts = value.split()
            if len(parts) != 2:
                raise InputFormatError(
                    "Line {}: {} must contain exactly two integers.".format(
                        line_number, field
                    )
                )
            try:
                coordinates[field] = (int(parts[0]), int(parts[1]))
            except ValueError as exc:
                raise InputFormatError(
                    "Line {}: {} values must be integers.".format(
                        line_number, field
                    )
                ) from exc

        size_line, _ = fields["Grid Size"]
        width, height = coordinates["Grid Size"]
        if width <= 0 or height <= 0:
            raise InputFormatError(
                "Line {}: grid width and height must both be positive.".format(
                    size_line
                )
            )

        obstacles_line, obstacles_text = fields["Obstacles"]
        obstacles = set()
        if obstacles_text.casefold() not in ("none", "-"):
            if not obstacles_text:
                raise InputFormatError(
                    "Line {}: provide obstacle coordinates or use 'none'.".format(
                        obstacles_line
                    )
                )

            position = 0
            while position < len(obstacles_text):
                while (position < len(obstacles_text) and
                       obstacles_text[position].isspace()):
                    position += 1

                match = _COORDINATE.match(obstacles_text, position)
                if match is None:
                    raise InputFormatError(
                        "Line {}: obstacles must be written as (x,y) pairs "
                        "separated by commas.".format(obstacles_line)
                    )

                obstacles.add((int(match.group(1)), int(match.group(2))))
                position = match.end()

                while (position < len(obstacles_text) and
                       obstacles_text[position].isspace()):
                    position += 1
                if position == len(obstacles_text):
                    break
                if obstacles_text[position] != ",":
                    raise InputFormatError(
                        "Line {}: separate obstacle coordinates with commas."
                        .format(obstacles_line)
                    )

                position += 1
                if not obstacles_text[position:].strip():
                    raise InputFormatError(
                        "Line {}: expected an obstacle coordinate after the "
                        "comma.".format(obstacles_line)
                    )

        start = coordinates["Start"]
        goal = coordinates["Goal"]
        for label, point, field in (
            ("Start", start, "Start"),
            ("Goal", goal, "Goal"),
        ):
            x, y = point
            if not (0 <= x < width and 0 <= y < height):
                line_number = fields[field][0]
                raise InputFormatError(
                    "Line {}: {} coordinate {} is outside the {}x{} grid."
                    .format(line_number, label, point, width, height)
                )

        for obstacle in obstacles:
            x, y = obstacle
            if not (0 <= x < width and 0 <= y < height):
                raise InputFormatError(
                    "Line {}: obstacle coordinate {} is outside the {}x{} grid."
                    .format(obstacles_line, obstacle, width, height)
                )

        if start in obstacles:
            raise InputFormatError(
                "Test case {}: start position {} is on an obstacle.".format(
                    case_number, start
                )
            )
        if goal in obstacles:
            raise InputFormatError(
                "Test case {}: goal position {} is on an obstacle.".format(
                    case_number, goal
                )
            )

        test_cases.append((width, height, start, goal, obstacles))

    return test_cases


class SearchResult(NamedTuple):
    reached: bool
    path: List[Position]
    nodes_expanded: int
    path_length: Optional[int]


def manhattan_distance(position: Position, goal: Position) -> int:
    return abs(position[0] - goal[0]) + abs(position[1] - goal[1])


def reconstruct_path(
    parent: Dict[Position, Position], start: Position, goal: Position
) -> List[Position]:
    path = [goal]
    current = goal
    while current != start:
        current = parent[current]
        path.append(current)
    path.reverse()
    return path


def greedy_best_first_search(
    width: int,
    height: int,
    start: Position,
    goal: Position,
    obstacles: Iterable[Position],
) -> SearchResult:
    if (not isinstance(width, int) or isinstance(width, bool) or
            not isinstance(height, int) or isinstance(height, bool) or
            width <= 0 or height <= 0):
        raise ValueError("Grid width and height must be positive integers.")

    if (not isinstance(start, (tuple, list)) or len(start) != 2 or
            not isinstance(goal, (tuple, list)) or len(goal) != 2):
        raise ValueError("Start and goal must be coordinate pairs (x, y).")

    for label, point in (("Start", start), ("Goal", goal)):
        if (not isinstance(point[0], int) or isinstance(point[0], bool) or
                not isinstance(point[1], int) or isinstance(point[1], bool)):
            raise ValueError("{} coordinates must be integers.".format(label))

    start = (start[0], start[1])
    goal = (goal[0], goal[1])

    def in_bounds(point: Position) -> bool:
        x, y = point
        return 0 <= x < width and 0 <= y < height

    if not in_bounds(start):
        raise ValueError("Start position {} is outside the grid.".format(start))
    if not in_bounds(goal):
        raise ValueError("Goal position {} is outside the grid.".format(goal))

    blocked = set()
    for obstacle in obstacles:
        if (not isinstance(obstacle, (tuple, list)) or len(obstacle) != 2 or
                not isinstance(obstacle[0], int) or isinstance(obstacle[0], bool) or
                not isinstance(obstacle[1], int) or isinstance(obstacle[1], bool)):
            raise ValueError("Obstacles must be coordinate pairs of integers.")

        point = (obstacle[0], obstacle[1])
        if not in_bounds(point):
            raise ValueError("Obstacle {} is outside the grid.".format(point))
        blocked.add(point)

    if start in blocked:
        raise ValueError("Start position {} is blocked.".format(start))
    if goal in blocked:
        raise ValueError("Goal position {} is blocked.".format(goal))

    # Queue order: heuristic first, then x and y for consistent tie-breaking.
    frontier = [(manhattan_distance(start, goal), start[0], start[1])]
    visited = {start}
    parent = {}
    nodes_expanded = 0
    moves = ((-1, 0), (1, 0), (0, -1), (0, 1))

    while frontier:
        _, x, y = heappop(frontier)
        current = (x, y)

        if current == goal:
            path = reconstruct_path(parent, start, goal)
            return SearchResult(True, path, nodes_expanded, len(path) - 1)

        nodes_expanded += 1
        for dx, dy in moves:
            neighbour = (x + dx, y + dy)
            if (not in_bounds(neighbour) or neighbour in blocked or
                    neighbour in visited):
                continue

            visited.add(neighbour)
            parent[neighbour] = current
            h_value = manhattan_distance(neighbour, goal)
            heappush(frontier, (h_value, neighbour[0], neighbour[1]))

    return SearchResult(False, [], nodes_expanded, None)


def solve_cases(cases: Iterable[ParsedInput]) -> List[SearchResult]:
    results = []
    for case_number, case in enumerate(cases, start=1):
        try:
            width, height, start, goal, obstacles = case
        except (TypeError, ValueError) as exc:
            raise ValueError(
                "Test case {} must contain width, height, start, goal and "
                "obstacles.".format(case_number)
            ) from exc

        results.append(
            greedy_best_first_search(width, height, start, goal, obstacles)
        )
    return results


def write_output(results: List[SearchResult], output_file: Path) -> None:
    lines = []
    for case_number, result in enumerate(results, start=1):
        lines.append("Test Case {}".format(case_number))
        lines.append("Goal Reached: {}".format(
            "Yes" if result.reached else "No"
        ))

        if result.reached:
            path_text = " -> ".join(
                "({}, {})".format(x, y) for x, y in result.path
            )
            lines.append("Path: {}".format(path_text))
            lines.append("Path Length: {}".format(result.path_length))
        else:
            lines.append("Path: Not found")
            lines.append("Path Length: N/A")

        lines.append("Nodes Expanded: {}".format(result.nodes_expanded))
        lines.append("")

    output_file.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    folder = Path(__file__).resolve().parent
    input_file = folder / "inputPS07.txt"
    output_file = folder / "outputPS07.txt"

    try:
        cases = parse_input(input_file)
        results = solve_cases(cases)
        write_output(results, output_file)
    except (InputFormatError, ValueError, OSError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 1

    print("Processed {} test case(s).".format(len(results)))
    print("Output saved to {}.".format(output_file.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())

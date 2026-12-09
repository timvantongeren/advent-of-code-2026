PROGRAM = "obbvb"

# Whoops misread that this is a repeating pattern, well this should work
ROUTE = "roygbv" * 10000


def solve(lines: list[str]) -> int:
    """Return the distance travelled when running ``PROGRAM`` on the route in ``lines``."""
    return travelled(ROUTE, lines[0])


class Robot:
    def __init__(self) -> None:
        self.location = 0
        self.travelled = 0

    def move_to(self, location: int):
        distance = location - self.location
        self.travelled += distance
        self.location = location


def travelled(route: str, program: str) -> int:
    """Return the distance a robot travels along ``route`` while executing ``program``."""
    robot = Robot()
    for i in program:
        ahead = route[robot.location + 1 :]
        next_location = ahead.index(i) + robot.location + 1
        robot.move_to(next_location)
    return robot.travelled

"""Shared compass-direction helpers for Vastu guidance."""

VASTU_DIRECTIONS = (
    "north",
    "northeast",
    "east",
    "southeast",
    "south",
    "southwest",
    "west",
    "northwest",
)


def direction_from_heading(heading_degrees: float) -> str:
    normalized_heading = heading_degrees % 360
    direction_index = int((normalized_heading + 22.5) // 45) % len(VASTU_DIRECTIONS)
    return VASTU_DIRECTIONS[direction_index]


def camera_view_directions(camera_direction: str) -> dict[str, str]:
    """Map a camera heading to approximate directions in the image."""
    direction = camera_direction.strip().lower()
    try:
        index = VASTU_DIRECTIONS.index(direction)
    except ValueError as error:
        raise ValueError(f"Invalid camera direction: {camera_direction}") from error

    return {
        "forward": VASTU_DIRECTIONS[index],
        "right": VASTU_DIRECTIONS[(index + 2) % len(VASTU_DIRECTIONS)],
        "behind": VASTU_DIRECTIONS[(index + 4) % len(VASTU_DIRECTIONS)],
        "left": VASTU_DIRECTIONS[(index - 2) % len(VASTU_DIRECTIONS)],
    }


def camera_direction_context(camera_direction: str) -> str:
    """Describe the approximate cardinal orientation of a room photo."""
    directions = camera_view_directions(camera_direction)
    return (
        f"The camera is facing {directions['forward']}; this is the viewing "
        "direction, not the room's location within a floor plan. Assuming the "
        "heading is accurate and the camera is level, the image's right side "
        f"faces {directions['right']}, its left side faces {directions['left']}, "
        f"and behind the camera is {directions['behind']}. Treat these as "
        "approximate orientation cues; do not infer unseen room features."
    )

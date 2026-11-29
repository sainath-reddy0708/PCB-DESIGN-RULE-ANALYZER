
from project import (
    Board, Component, Track,
    DesignRules, PCBDesign
)


def load_design(filename):
    board = None
    components = []
    tracks = []
    rules = DesignRules()

    with open(filename, "r") as file:
        for line_number, line in enumerate(file, 1):
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split()
            command = parts[0].upper()

            try:
                if command == "BOARD":
                    board = Board(
                        float(parts[1]),
                        float(parts[2])
                    )

                elif command == "COMPONENT":
                    components.append(
                        Component(
                            parts[1],
                            float(parts[2]),
                            float(parts[3]),
                            float(parts[4]),
                            float(parts[5])
                        )
                    )

                elif command == "TRACK":
                    tracks.append(
                        Track(
                            parts[1],
                            float(parts[2]),
                            float(parts[3]),
                            float(parts[4]),
                            float(parts[5]),
                            float(parts[6])
                        )
                    )

                elif command == "RULES":
                    rules = DesignRules(
                        float(parts[1]),
                        float(parts[2])
                    )

                else:
                    raise ValueError(
                        f"Unknown command: {command}"
                    )

            except (ValueError, IndexError) as error:
                raise ValueError(
                    f"Invalid data at line {line_number}: {line}"
                ) from error

    if board is None:
        raise ValueError("BOARD definition is missing")

    if board.width <= 0 or board.height <= 0:
        raise ValueError("Board dimensions must be positive")

    for component in components:
        if component.width <= 0 or component.height <= 0:
            raise ValueError(
                f"Invalid dimensions for {component.name}"
            )

    for track in tracks:
        if track.width <= 0:
            raise ValueError(
                f"Invalid width for {track.name}"
            )

    if rules.min_track_width < 0 or rules.min_clearance < 0:
        raise ValueError("Design rules cannot be negative")

    return PCBDesign(
        board, components, tracks, rules
    )


def save_report(filename, violations):
    with open(filename, "w") as file:
        file.write("PCB DESIGN RULE ANALYSIS REPORT\n")
        file.write("=" * 40 + "\n")

        if not violations:
            file.write("No design rule violations found.\n")
        else:
            for index, violation in enumerate(
                violations, 1
            ):
                file.write(
                    f"{index}. {violation}\n"
                )

        file.write(
            f"\nTotal violations: {len(violations)}\n"
        )

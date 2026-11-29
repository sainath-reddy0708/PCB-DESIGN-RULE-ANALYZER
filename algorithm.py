
def check_board_boundaries(design):
    violations = []

    board = design.board

    for component in design.components:
        if (
            component.x < 0
            or component.y < 0
            or component.x + component.width > board.width
            or component.y + component.height > board.height
        ):
            violations.append(
                f"Component {component.name} exceeds board boundaries"
            )

    for track in design.tracks:
        margin = track.width / 2

        for x, y, point_name in [
            (track.x1, track.y1, "start"),
            (track.x2, track.y2, "end")
        ]:
            if (
                x - margin < 0
                or y - margin < 0
                or x + margin > board.width
                or y + margin > board.height
            ):
                violations.append(
                    f"Track {track.name} {point_name} point "
                    "exceeds board boundaries"
                )

    return violations


def check_track_width(design):
    violations = []

    for track in design.tracks:
        if track.width < design.rules.min_track_width:
            violations.append(
                f"Track {track.name}: width {track.width} mm "
                f"is below minimum "
                f"{design.rules.min_track_width} mm"
            )

    return violations


def check_component_overlap(design):
    violations = []
    components = design.components

    for i in range(len(components)):
        for j in range(i + 1, len(components)):
            a = components[i]
            b = components[j]

            overlap_x = (
                a.x < b.x + b.width
                and a.x + a.width > b.x
            )

            overlap_y = (
                a.y < b.y + b.height
                and a.y + a.height > b.y
            )

            if overlap_x and overlap_y:
                violations.append(
                    f"Components {a.name} and {b.name} overlap"
                )

    return violations


def check_component_clearance(design):
    violations = []
    components = design.components
    minimum = design.rules.min_clearance

    for i in range(len(components)):
        for j in range(i + 1, len(components)):
            a = components[i]
            b = components[j]

            gap_x = max(
                b.x - (a.x + a.width),
                a.x - (b.x + b.width),
                0
            )

            gap_y = max(
                b.y - (a.y + a.height),
                a.y - (b.y + b.height),
                0
            )

            distance = (gap_x ** 2 + gap_y ** 2) ** 0.5

            if distance < minimum and distance > 0:
                violations.append(
                    f"Components {a.name} and {b.name}: "
                    f"clearance {distance:.2f} mm is below "
                    f"minimum {minimum:.2f} mm"
                )

    return violations


def analyze_design(design):
    violations = []

    violations.extend(check_board_boundaries(design))
    violations.extend(check_track_width(design))
    violations.extend(check_component_overlap(design))
    violations.extend(check_component_clearance(design))

    return violations

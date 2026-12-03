puzzle_input = "ryvgrvvyoovvoyygyrvogorovroogoyoryyyrgvovrvoyovgovovorygvggooogrryvygrvggrgroyvvgvoyororooyroorroygvvrrryyyvgvvooyvvyvgrgogoorrvvgvyvooyvgrvovoygrryroovoogvrgyyogrryyyoovvoyyyyyvyovvooyvvoyggyoooryyryoyoyryygrovoovrooyrgogorovvrovgrvyoorvoyyovyoyroorrrvgvogyyoovoovgryrgoogovrgvoyvvoorvoovvrgyroogrovoyooyvrvgryorgyoogyvgrryggrggrvovovvroygovgyvororvgrgyroorvgvyrgvoorryroyoygovovygoorryyoooggoooyoygvgvrgooovoyovoryvrorrorgygyrgogyrgggyyooovvygoyogvvoogrgoorrovvovovggvroyrvgvvvooyvovrooyroorvyyyyoygoyooogyogvvoygyrvrrroyrvoooooryovvyryovoyvgvrroooyvvvgyrgoooyooogrrorvroyyvroyvogvyvyorovooyroyrogoooryryyrrogogrgorrgrovyoyovvvvygovovovvrogggvvovrogoyvvorooyyryvoyvvrgooyvvvygrvrggvrorogvvovoorvyyvoogrgoroorvoorgvyryorvgggvyyogogyooovgrvvoovyyrrryryyroovyryvryovrgrorvrvvogoovoryoyoyrvvoorgyogvvvgogyrrvgrrvoogyrgggorvoorovrvyovyroroyoygyoyroyovyyvogoyygryvorgroyyygryvryrgrygvggvggryyyoovvyovyyygyorvvyyyorvgrrvrvyrvooooryooooogogvyrgvvggyrogovorryvvoyoorrvryyyrooroooogrogryvvvgggr"

def compute_distance(instructions: str):
    waypoints = ["r", "o", "y", "g", "b", "v"]

    instructions = "r" + instructions # Start at red

    distance = 0

    for i in range(0, len(instructions)-1):
        curr = waypoints.index(instructions[i])
        next = waypoints.index(instructions[i + 1])

        dif = abs(next - curr) # Get dist between waypoint indexes

        # If the next waypoint appears after curr in the sequence
        if next > curr:
            distance += dif # Add the distance
        else:
            distance += len(waypoints) - dif # Wrap around

    return distance

def generate_longest_path(instructions: str):
    long_order = "rvbgyo"

    # Sort the instructions string using the long_order char order
    return "".join(sorted(list(instructions), key=lambda word: [long_order.index(c) for c in word]))



print(compute_distance(generate_longest_path(puzzle_input)))

from collections import Counter

COLORS = ["r", "o", "y", "g", "b", "v"]
COLOR_INDEX = {c: i for i, c in enumerate(COLORS)}


def max_rearranged_distance(program: str, start: str = "r") -> int:
    program = program.strip()
    counts = Counter(program)
    current = COLOR_INDEX[start]
    total_distance = 0

    for _ in range(len(program)):
        # Greedily pick the available color with the largest step distance (6 down to 1)
        for dist in range(6, 0, -1):
            target = (current + dist) % 6
            color = COLORS[target]
            if counts[color] > 0:
                counts[color] -= 1
                total_distance += dist
                current = target
                break

    return total_distance


if __name__ == "__main__":
    program = (
        "borgvbrgorgvgvovorbbbrvbvbooogooogrorgbbrrbgrrgrvogobgrggogbvvobrrgrorbrvrr"
        "bogvrvgbrovbvobogbrgbrvrrgoggvrbgvrvbrrbogorggvogvgrgrrbgbggrgvgvbgoggrggrg"
        "ogogovogrobgvggrgrrvororboggbgbrrgrbbbrrovvbggoorogvogvorvbovorrbgvooobgrgb"
        "vggvvgobgvgrgvgrrrrogovbrgvgbggovbgrbogobvvbvggobobrrgoorvgbbovorrvgggogbgr"
        "robrbboggbgrvvobgvrbrrvbbggogvogggvrooogbbooogbbbrgbgvbgrgggvgrggogrrggrorr"
        "voobboggogvbrbrrgrrgvgggbrgrobvobvgbroobbvrrogroggovvogrvgvgboggggvbgvvvogo"
        "borggrvvorbovrrgggogggvroovoobvobbrbrbvrovvvgvgggorrobgrgrbgvovogbgogogggbb"
        "rrbrrvgbbrgbbbgrgvoovobovggggrrgbbbvgrrbgorvoboobvroggrggorovrrorgvbvgvggvg"
        "ooogggorvbogbgroggovgogrorvvvgrgbvbogrrgbrgvoobggrgbbgoggbbgrgogrboorggggb"
        "vgovrvoobvbgggvogborvgvrgooobooovgggroogrggovrgbgoorgvovgroobgbgovgbgrvvgrb"
        "bbooogorvrrrvorbroovobobogvoorgrrrrorrgrggorovgvobrrrrooorobobgrrvgggobvbgr"
        "vbbroobvooroobggbooobrbobogbbbggbvrrogbgvbgvrorborgrvvvbrooogovrgbrggrrorbo"
        "obbrbgrbgrgbgorrgbvobvoborbbgrgvorbvgvggrbbobrggorbrvggrogvrgbgoobvbgovvogg"
        "ggbvbrbvbgbobvorvbggb"
    )
    print(max_rearranged_distance(program))

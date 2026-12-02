COLOR_INDEX = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def total_distance(program: str, start: str = "r", cycle_len: int = 6) -> int:
    current = COLOR_INDEX[start]
    distance = 0

    for instruction in program.strip():
        target = COLOR_INDEX[instruction]
        step = (target - current) % cycle_len
        distance += cycle_len if step == 0 else step
        current = target

    return distance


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
    print(total_distance(program))

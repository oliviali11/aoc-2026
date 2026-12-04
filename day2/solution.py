import sys
from collections import defaultdict

instructions = sys.stdin.read().replace('\n', '')
waypoints = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

def distance_traveled():
    distance = 0
    current = 'r'

    for i in range(len(instructions)):
        from_point = waypoints[current]
        to_point = waypoints[instructions[i]]

        if to_point <= from_point:
            distance += 6 - abs(from_point-to_point)
        else:
            distance += abs(from_point-to_point)

        current = instructions[i]

    return distance

def rearrange_distance_traveled():
    distance = 0
    current = 'r'
    counts = defaultdict(int)

    for color in instructions:
        counts[color] += 1

    for _ in range(len(instructions)):
        from_point = waypoints[current]

        all_choices = []
        for color in counts:
            to_point = waypoints[color]
            cur_distance = 0
            if to_point <= from_point:
                cur_distance += 6 - abs(from_point-to_point)
            else:
                cur_distance += abs(from_point-to_point)
            all_choices.append((cur_distance, color))

        all_choices.sort(reverse=True)
        max_distance, next_color = all_choices[0]

        distance += max_distance

        counts[next_color] -= 1
        if counts[next_color] == 0:
            del counts[next_color]

        current = next_color

    return distance

ans1 = distance_traveled()
print(ans1)

ans2 = rearrange_distance_traveled()
print(ans2)
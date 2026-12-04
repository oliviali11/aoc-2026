import sys
from collections import Counter

ids = [int(line.strip()) for line in sys.stdin if line.strip()]

def most_common_ids():
    return Counter(ids).most_common(3)

def least_common_ids():
    return Counter(ids).most_common()[:-4:-1]

ans1 = most_common_ids()
print(ans1)

ans2 = least_common_ids()
print(ans2)



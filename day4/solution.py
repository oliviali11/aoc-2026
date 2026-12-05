import sys 

barcode_input = sys.stdin.read().strip().splitlines()

def get_instructions(barcodes):
    ans = 0

    for barcode in barcodes:
        n = len(barcode)
        for length in range(1, n+1):
            # print("len = " + str(length))
            pattern = list(barcode[:length])
            last_section = (n // length) * length
            found = True
            # print(pattern)
            for section in range(length, last_section+1, length):
                for i in range(length):
                    index = section+i 
                    if index >= n:
                        break 
                    if pattern[index % length] != barcode[index] and pattern[index % length] != '?' and barcode[index] != '?':
                        found = False
                        break 
                    if barcode[index] != '?':
                        pattern[index % length] = barcode[index] 
                # print(pattern)
            if found:
                ans += length 
                break

    return ans

def long_get_instructions():
    single_line = ["".join(barcode_input)]

    return get_instructions(single_line)

ans1 = get_instructions(barcode_input)
print(ans1)

ans2 = long_get_instructions()
print(ans2)


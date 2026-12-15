
import bisect, glob
n, = glob.glob('/input/*')
for line in list(open(n))[2::2]:
    rows = []
    for value in map(int, line.split()):
        start = bisect.bisect(rows, value-1)
        rows[start:start + 1] = value,
    print(len(rows), file = open(n.replace('in','out'),'a'))
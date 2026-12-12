import bisect, glob
path, = glob.glob('/input/*')
for line in list(open(path))[2::2]:
    lis = []
    for value in map(int, line.split()):
        i = bisect.bisect(lis, value - 1)
        lis[i:i+1] = value,
    print(len(lis), file=open(path.replace('in', 'out'), 'a'))
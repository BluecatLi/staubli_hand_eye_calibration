import os
import matplotlib.pyplot as plt

out_dir = "/media/yufan/Datas/data/2022/0607/exp1/posneg.txt"
# ratio = {}
pos = []
neg = []
with open(out_dir, 'r') as f:
    for line in f.readlines():
        pos.append(float(line.strip().split()[0]))
        neg.append(float(line.strip().split()[1]))
        # print(line.strip().split()[0])
        # print(line.strip().split()[1])
index = list(range(1, len(pos)+1))

plt.plot(index, pos, label='positive')
plt.plot(index, neg, label='negative')
plt.xlabel('Frame index')
plt.ylabel('Ratio')
plt.title('Ratio of positive and negetive pixels')
plt.savefig('/media/yufan/Datas/data/2022/0607/exp1/posneg.png')
plt.legend()
plt.show()

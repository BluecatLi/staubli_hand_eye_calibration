import os
import matplotlib.pyplot as plt

out_dir = "/media/yufan/Datas/data/2022/0607/exp1/ratio.txt"
# ratio = {}
ratio = []
with open(out_dir, 'r') as f:
    for line in f.readlines():
        ratio.append(0.3 / float(line.strip()))
index = list(range(1, len(ratio)+1))
# print(ratio[1])
# print(len(ratio))

# Save event ratio image
# plt.plot(index, ratio)
# plt.ylim(0, 0.3)
# plt.xlabel('Frame index')
# plt.ylabel('Ratio')
# plt.title('Ratio of pixels where events occur')
# plt.savefig('/media/yufan/Datas/data/2022/0607/exp1/ratio.png')
# plt.show()


# Save average event number
avg = ratio
plt.plot(index, avg)
plt.xlabel('Frame index')
plt.ylabel('Average number')
plt.title('Average event number at all pixels with events')
plt.savefig('/media/yufan/Datas/data/2022/0607/exp1/average.png')
plt.show()

import os
import numpy as np


out_dir = "/media/yufan/Datas/data/2022/0607/exp1/posneg.txt"
file_dir = "/media/yufan/Datas/data/2022/0607/exp1/distribution"
dir_list = os.listdir(file_dir)
dir_list.sort(key=lambda x: int(x[:-4]))
leftup = {}
rightdown = {}
pos = []
neg = []
for file in dir_list:
    f = open(file_dir+"/"+file, 'r')
    print(file_dir+"/"+file, 'r')
    pos_count = 0
    neg_count = 0
    for i, line in enumerate(f):
        if(i == 0):
            leftup[0] = int(line.split()[0])
            leftup[1] = int(line.split()[1])
            rightdown[0] = int(line.split()[2])
            rightdown[1] = int(line.split()[3])
        else:
            for iv in line.split():
                if(int(iv) > 0):
                    pos_count += 1
                elif(int(iv) < 0):
                    neg_count += 1
    pos.append(pos_count / ((rightdown[0] - leftup[0])
                            * (rightdown[1] - leftup[1])))
    neg.append(neg_count / ((rightdown[0] - leftup[0])
                            * (rightdown[1] - leftup[1])))

f = open(out_dir, "w")
for p, n in zip(pos, neg):
    f.write(f"{p} {n}\n")
f.close()

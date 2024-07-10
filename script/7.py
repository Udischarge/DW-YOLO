import json
import matplotlib.pyplot as plt

# 从.json文件中读取数据
with open('C:/Users/关宁/Desktop/定位损失.json', 'r') as file:
    data1 = json.load(file)
with open('C:/Users/关宁/Desktop/定位损失1.json', 'r') as file:
    data2 = json.load(file)
# 提取x轴和y轴数据
x_data1 = [item[1] for item in data1]
y_data1 = [item[2] for item in data1]

# 提取第二个曲线的x轴和y轴数据
x_data2 = [item[1] for item in data2]
y_data2 = [item[2] for item in data2]

# 设置字体格式和字号大小
plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 14

# 绘制曲线图
plt.plot(x_data1, y_data1, linestyle='-', color='red', label='W-CIOU')
plt.plot(x_data2, y_data2, linestyle='-', color='blue', label='IOU-Loss')
plt.xlabel('iteration')
plt.ylabel('loss cls')
#plt.title('bbox loss ')
plt.legend()
plt.show()
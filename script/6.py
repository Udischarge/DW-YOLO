import json
import matplotlib.pyplot as plt

# 读取COCO格式的标注文件
with open('C:/Users/关宁/Desktop/annotations/instances_train2017.json', 'r') as f:
    coco_data = json.load(f)

category_names = {
    0: 'Boeing737',
    1: 'Boeing747',
    2: 'Boeing777',
    3: 'Boeing787',
    4: 'C919',
    5: 'A220',
    6: 'A321',
    7: 'A330',
    8: 'A350',
    9: 'ARJ21',
    10: 'other-airplane'
}

categories = {}  # 用于存储类别和对应的数量

# 遍历每个标注条目，统计类别数和每个类别的数目
for annotation in coco_data['annotations']:
    category_id = annotation['category_id']
    if category_id in categories:
        categories[category_id] += 1
    else:
        categories[category_id] = 1

# 按类别ID排序
sorted_categories = sorted(categories.items(), key=lambda x: x[0])

# 设置字体格式和字号大小
plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 14

colors = ['red', 'blue', 'green', 'orange', 'purple', 'pink', 'yellow', 'cyan', 'magenta', 'brown', 'gray']

# 绘制柱状图


# 绘制柱状图
plt.figure(figsize=(10, 5))
plt.barh([category_names[id] for id, _ in sorted_categories], [count for _, count in sorted_categories], color=colors)
#plt.xlabel('Category')
plt.xlabel('Count')
#plt.title('Category Count')

# 倾斜横坐标标签
#plt.xticks(rotation=45)
plt.show()
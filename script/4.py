import json
import matplotlib.pyplot as plt

# 加载JSON文件
with open('C:/Users/关宁\Desktop/1/instances_train2017.json', 'r') as f:
    data = json.load(f)

# 统计目标尺寸
object_area_ratios = []
for annotation in data['annotations']:
    image_id = annotation['image_id']
    bbox = annotation['bbox']
    width = bbox[2]
    height = bbox[3]
    area = width * height
    image_area = data['images'][image_id]['width'] * data['images'][image_id]['height']
    object_area_ratio = area / image_area
    object_area_ratios.append(object_area_ratio)

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 12

# 绘制面积占比统计柱状图
plt.figure(figsize=(8, 6))
plt.hist(object_area_ratios, bins=20, range=(0.0, 0.045), edgecolor='black')
plt.xlabel('Object Area / Image Area')
plt.ylabel('Count')
#plt.title('Object Area Ratio Distribution')
plt.show()
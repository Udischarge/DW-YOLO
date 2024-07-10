import json

# 读取原始的COCO JSON文件
with open('C:/Users/关宁/Desktop/annotations/instances_val2017.json', 'r') as f:
    coco_data = json.load(f)

# 将所有目标类别都修改为统一的类别
new_category_name = "plane"
new_category_id = 1  # 新的类别ID
for annotation in coco_data['annotations']:
    annotation['category_id'] = new_category_id

# 修改categories中的类别名称和ID
coco_data['categories'] = [{"id": new_category_id, "name": new_category_name}]

# 保存修改后的JSON文件
with open('C:/Users/关宁/Desktop/1/instances_val2017.json', 'w') as f:
    json.dump(coco_data, f)

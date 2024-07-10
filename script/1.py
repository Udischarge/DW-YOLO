import os
import json
import glob
import xml.etree.ElementTree as ET

# 定义目标类别和ID映射
category_id_mapping = {
    'Boeing737': 0,
    'Boeing747': 1,
    'Boeing777': 2,
    'Boeing787': 3,
    'C919': 4,
    'A220': 5,
    'A321': 6,
    'A330': 7,
    'A350': 8,
    'ARJ21': 9,
    'other-airplane': 10
}

# 初始化coco dataset字典结构
coco_data = {
    "images": [],
    "type": "instances",
    "annotations": [],
    "categories": []
}

image_id = 0
annotation_id = 0

for xml_file in glob.glob("D:/test1/新建文件夹/labelXml/*.xml"):

    # 解析xml文件
    tree = ET.parse(xml_file)
    root = tree.getroot()

    width = int(root.find(".//width").text)
    height = int(root.find(".//height").text)

    image_info = {
        "file_name": os.path.basename(xml_file).replace('.xml', '.png'),
        "height": height,
        "width": width,
        "id": image_id
    }

    coco_data['images'].append(image_info)

    for obj in root.findall(".//object"):
        category_name = obj.find(".//name").text
        if category_name not in category_id_mapping:
            continue

        points_text_list = [pt.text for pt in obj.findall(".//point")]

        # 假设点是按照顺时针或逆时针顺序列出的，那么左上角点应该是x,y最小值，右下角点应该是x,y最大值。
        xmin, ymin, xmax, ymax = float("inf"), float("inf"), float("-inf"), float("-inf")

        for pt_text in points_text_list:
            x_str, y_str = pt_text.split(',')
            x_pt, y_pt = float(x_str), float(y_str)

            xmin = min(xmin, x_pt)
            ymin = min(ymin, y_pt)
            xmax = max(xmax, x_pt)
            ymax = max(ymax, y_pt)

    bbox_width, bbox_height = xmax - xmin, xmax - xmin

    annotation_info = {
        "bbox": [xmin, ymin, bbox_width, bbox_height],
        "category_id": category_id_mapping[category_name],
        "image_id": image_id,
        "id": annotation_id,
    }

    coco_data["annotations"].append(annotation_info)
    annotation_id += 1

for cat in category_id_mapping.keys():
    cat_info = {
        "supercategory": "none",
        "id": category_id_mapping[cat],
        "name": cat}
    coco_data["categories"].append(cat_info)

with open("D:/test1/新建文件夹/output.json", mode='w') as f:
    json.dump(coco_data, f)

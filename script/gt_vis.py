import os
import cv2
import json
from tqdm import tqdm
from visualize import vis_gt

"""
从coco格式中可视化gt
"""

# color_dict = {
#     'Boeing737': (0, 114, 189),
#     'Boeing747': (217, 83, 25),
#     'Boeing777': (237, 177, 32),
#     'Boeing787': (126, 47, 142),
#     'C919': (119, 172, 48),
#     'A220': (77, 190, 238),
#     'A321': (162, 20, 47),
#     'A330': (77, 77, 77),
#     'A350': (153, 153, 153),
#     'ARJ21': (255, 0, 0),
#     'other-airplane': (255, 128, 0),
# }

def vis_coco(coco_json, img_dir, save_dir):
    with open(coco_json, 'r') as f:
        data = json.load(f)

    for img_info in tqdm(data["images"]):
        img_name = img_info["file_name"]
        img_path = os.path.join(img_dir, img_name)
        img = cv2.imread(img_path)
        # cv2.imshow("img", img)
        # cv2.waitKey(0)
        boxes = []
        cls_ids = []
        categorys = []

        for ann in data['annotations']:
            if ann['image_id'] == img_info['id']:
                bbox = ann['bbox']
                category_id = ann['category_id']
                category = data['categories'][category_id]['name']
                x, y, w, h = [int(i) for i in bbox]
                boxes.append([x, y, x+w, y+h])
                cls_ids.append(category_id)
                categorys.append(category)

        img = vis_gt(img, boxes, cls_ids, categorys)
        cv2.imwrite(os.path.join(save_dir, img_name), img)

        # cv2.imshow("img", img)
        # cv2.waitKey(0)



if __name__ == "__main__":
    coco_json = "/workspace/data/remotePlane/coco/annotations/instances_train2017.json"
    img_dir = "/workspace/data/remotePlane/coco/train2017"
    save_dir = "/workspace/data/remotePlane/coco/train2017_gt"
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
    vis_coco(coco_json, img_dir, save_dir)
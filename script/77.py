import cv2
import numpy as np
# 读取图像
image = cv2.imread('D:/ku/123.png')
if image is None:
    print("Error: Unable to read image file")
    exit(1)
#
crop_height, crop_width = 500, 600  # 指定裁剪区域的高度和宽度

# 获取原始图像的高度和宽度
image_height, image_width = image.shape[0], image.shape[1]

# 计算随机裁剪区域的起始点
start_x = np.random.randint(0, image_width - crop_width + 1)
start_y = np.random.randint(0, image_height - crop_height + 1)

# 根据随机起始点和裁剪区域的大小进行裁剪
cropped_image = image[start_y:start_y+crop_height, start_x:start_x+crop_width]

# 显示裁剪后的图像
cv2.imshow('Cropped Image', cropped_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite('D:/ku/flipped_image.png', cropped_image)


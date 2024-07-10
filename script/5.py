import cv2
import numpy as np
import matplotlib.pyplot as plt

# 加载两张图像
image1 = cv2.imread('data6/coco/test2017/259.png')  # 替换为您的图像路径
image2 = cv2.imread('data6/coco/test2017/365.png')  # 替换为您的图像路径

# 将图像转换为浮点数类型
image1 = image1.astype(np.float32) / 255.0
image2 = image2.astype(np.float32) / 255.0

# 旋转图像2
angle = 270  # 旋转角度
rows, cols, _ = image2.shape
M = cv2.getRotationMatrix2D((cols/2, rows/2), angle, 1)
image2_rotated = cv2.warpAffine(image2, M, (cols, rows))

# mixup 参数
alpha = 0.5  # 可以根据需要调整

# 进行 mixup
mixed_image = alpha * image1 + (1 - alpha) * image2_rotated
mixed_image = np.clip(mixed_image, 0, 1)  # 将值截断在 [0, 1] 范围内

mixed_image_path = 'results/1/mixed_image.png'  # 指定保存位置和文件名
mixed_image_uint8 = (mixed_image * 255).astype(np.uint8)  # 将图像转换回整数类型（0-255）
cv2.imwrite(mixed_image_path, cv2.cvtColor(mixed_image_uint8, cv2.COLOR_BGR2RGB))  # 保存混合后的图像为文件

# 可视化 mixup 后的图像
plt.figure(figsize=(10, 5))
plt.subplot(1, 3, 1)
plt.title('Image 1')
plt.imshow(cv2.cvtColor(image1, cv2.COLOR_BGR2RGB))
plt.subplot(1, 3, 2)
plt.title('Image 2')
plt.imshow(cv2.cvtColor(image2, cv2.COLOR_BGR2RGB))
plt.subplot(1, 3, 3)
plt.title(f'Mixup (alpha={alpha})')
plt.imshow(cv2.cvtColor(mixed_image, cv2.COLOR_BGR2RGB))
plt.show()
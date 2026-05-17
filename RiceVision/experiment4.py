import cv2
import numpy as np


# 实验4：阈值分割并通过连通域统计米粒数量

# 读取实验2生成的中值滤波图，用于阈值分割
median = cv2.imread("experiment2_median.jpg", cv2.IMREAD_GRAYSCALE)
if median is None:
    raise FileNotFoundError("未找到 experiment2_median.jpg，请先运行 experiment2.py。")

# 使用 Otsu 自动阈值法进行二值分割
# 米粒通常比背景更亮，因此使用 THRESH_BINARY 得到白色米粒区域
_, binary = cv2.threshold(median, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 形态学开运算：去除小噪声点
kernel = np.ones((3, 3), np.uint8)
binary_open = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel, iterations=1)

# 形态学闭运算：填补米粒内部的小空洞
binary_clean = cv2.morphologyEx(binary_open, cv2.MORPH_CLOSE, kernel, iterations=2)

# 连通域分析
# num_labels 包含背景，因此实际米粒数量需要减去背景
num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(
    binary_clean, connectivity=8
)

# 过滤面积过小的连通域，避免把噪声误认为米粒
min_area = 30
rice_count = 0

# 将灰度图转换为彩色图，方便绘制统计结果
result = cv2.cvtColor(median, cv2.COLOR_GRAY2BGR)

for label_id in range(1, num_labels):
    area = stats[label_id, cv2.CC_STAT_AREA]
    if area < min_area:
        continue

    rice_count += 1

    x = stats[label_id, cv2.CC_STAT_LEFT]
    y = stats[label_id, cv2.CC_STAT_TOP]
    w = stats[label_id, cv2.CC_STAT_WIDTH]
    h = stats[label_id, cv2.CC_STAT_HEIGHT]
    center_x, center_y = centroids[label_id]

    # 绘制米粒外接矩形和编号
    cv2.rectangle(result, (x, y), (x + w, y + h), (0, 0, 255), 1)
    cv2.putText(
        result,
        str(rice_count),
        (int(center_x), int(center_y)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.4,
        (255, 0, 0),
        1,
        cv2.LINE_AA,
    )

# 保存阈值分割图和连通域统计标注图
cv2.imwrite("experiment4_binary.jpg", binary_clean)
cv2.imwrite("experiment4_connected_components.jpg", result)

print("实验4完成：已生成阈值分割图 experiment4_binary.jpg")
print("实验4完成：已生成连通域统计图 experiment4_connected_components.jpg")
print(f"米粒数量：{rice_count}")

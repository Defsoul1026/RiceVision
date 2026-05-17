import cv2


# 实验2：对灰度米粒图像进行中值滤波

# 读取实验1生成的灰度图
gray = cv2.imread("experiment1_gray.jpg", cv2.IMREAD_GRAYSCALE)
if gray is None:
    raise FileNotFoundError("未找到 experiment1_gray.jpg，请先运行 experiment1.py。")

# 中值滤波可以有效去除椒盐噪声，同时较好保留边缘信息
median = cv2.medianBlur(gray, 5)

# 保存中值滤波结果
cv2.imwrite("experiment2_median.jpg", median)

print("实验2完成：已生成中值滤波图 experiment2_median.jpg")

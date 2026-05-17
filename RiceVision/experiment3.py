import cv2


# 实验3：对滤波后的米粒图像进行边缘检测

# 读取实验2生成的中值滤波图
median = cv2.imread("experiment2_median.jpg", cv2.IMREAD_GRAYSCALE)
if median is None:
    raise FileNotFoundError("未找到 experiment2_median.jpg，请先运行 experiment2.py。")

# 使用 Canny 算子进行边缘检测
# 低阈值和高阈值可根据图像亮度、噪声情况适当调整
edges = cv2.Canny(median, 50, 150)

# 保存边缘检测结果
cv2.imwrite("experiment3_edges.jpg", edges)

print("实验3完成：已生成边缘检测图 experiment3_edges.jpg")

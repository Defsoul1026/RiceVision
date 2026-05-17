import cv2


# 实验1：读取米粒图像并进行灰度化

# 读取原始米粒图像
image = cv2.imread("rice.jpg")
if image is None:
    raise FileNotFoundError("未找到 rice.jpg，请确认图像文件与代码在同一目录下。")

# 将彩色图像转换为灰度图像
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 保存灰度化结果
cv2.imwrite("experiment1_gray.jpg", gray)

print("实验1完成：已生成灰度图 experiment1_gray.jpg")

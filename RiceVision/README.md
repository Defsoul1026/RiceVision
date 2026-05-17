# 米粒图像处理与计数实验

这是一个计算机视觉课程实验项目，使用 Python 和 OpenCV 对米粒图像进行预处理、边缘检测、阈值分割，并通过连通域分析统计米粒数量。

## 实验内容

1. 读取米粒图像
2. 灰度化
3. 中值滤波
4. 边缘检测
5. 阈值分割
6. 连通域统计米粒数量

## 项目结构

```text
.
├── rice.jpg                              # 原始米粒图像
├── experiment1.py                        # 实验1：读取图像并灰度化
├── experiment2.py                        # 实验2：中值滤波
├── experiment3.py                        # 实验3：边缘检测
├── experiment4.py                        # 实验4：阈值分割与连通域统计
├── requirements.txt                      # Python 依赖
├── experiment1_gray.jpg                  # 灰度化结果
├── experiment2_median.jpg                # 中值滤波结果
├── experiment3_edges.jpg                 # 边缘检测结果
├── experiment4_binary.jpg                # 阈值分割结果
└── experiment4_connected_components.jpg  # 连通域标注结果
```

## 环境要求

- Python 3
- OpenCV
- NumPy

安装依赖：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 运行方法

按顺序运行 4 个实验脚本：

```bash
python experiment1.py
python experiment2.py
python experiment3.py
python experiment4.py
```

运行完成后会生成各阶段处理结果图片，并在终端输出米粒数量。

## 实验结果

当前图像 `rice.jpg` 的连通域统计结果为：

```text
米粒数量：42
```

输出文件说明：

- `experiment1_gray.jpg`：灰度图
- `experiment2_median.jpg`：中值滤波图
- `experiment3_edges.jpg`：边缘检测图
- `experiment4_binary.jpg`：阈值分割图
- `experiment4_connected_components.jpg`：连通域统计标注图

## 方法说明

本实验先将原始米粒图像转换为灰度图，再使用中值滤波去除噪声。随后使用 Canny 算子进行边缘检测，并使用 Otsu 自动阈值法完成二值分割。最后通过 `connectedComponentsWithStats` 进行连通域分析，过滤面积较小的噪声区域，统计有效米粒数量。

# 🔬 科研数据分析工具

Research Data Analysis Tool

基于 Python、Streamlit 和 Plotly 开发的在线科研数据分析
与交互式绘图工具，适用于实验数据处理及科研可视化。

## 🌐 在线访问

- [在线使用科研工具](https://chenhongyu-research.streamlit.app/)
- [个人科研主页](https://chenhongyu-energy.github.io/)

## ✨ 主要功能

- 手动输入实验数据
- Excel 和 CSV 文件导入
- 平均值、最大值、最小值及样本标准差计算
- 自定义 X 轴与 Y 轴
- 多组实验数据对比
- 双 Y 轴科研绘图
- 自定义曲线颜色、线宽及数据点大小
- 自定义坐标轴范围及刻度
- PNG、SVG 图片导出
- CSV 数据导出
## 📸 项目运行展示

### 科研数据分析界面

![科研数据分析工具首页](screenshots/home.png)

支持实验数据导入、基础统计及交互式数据处理。

### 电池循环性能分析

![电池循环性能双Y轴曲线](screenshots/chart.png)

使用模拟数据展示放电比容量与库仑效率的变化趋势。
## 🛠️ 技术栈

| 技术 | 用途 |
|---|---|
| Python | 核心编程语言 |
| Streamlit | 交互式网页开发 |
| NumPy | 数值计算 |
| Pandas | 数据处理 |
| Plotly | 交互式科研绘图 |
| Openpyxl | Excel 文件处理 |
| Kaleido | 静态图片导出 |

## 🚀 本地部署

以下命令适用于 Windows PowerShell。

建议使用 Python 3.12，并提前安装 Git。

### 1. 克隆项目

```powershell
git clone https://github.com/chenhongyu-energy/research-data-tool.git
cd research-data-tool
```

### 2. 创建虚拟环境

```powershell
python -m venv .venv
```

### 3. 安装项目依赖

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. 启动应用

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

浏览器访问 http://127.0.0.1:8501

静态图片导出还需要安装 Chrome 或 Chromium。

## 📊 示例数据

以下为模拟电池循环性能数据。

| 循环次数 | 放电比容量 (mAh/g) | 库仑效率 (%) |
|---|---|---|
| 1 | 158.6 | 92.3 |
| 2 | 157.8 | 96.5 |
| 3 | 157.2 | 98.1 |
| 4 | 156.9 | 98.6 |
| 5 | 156.5 | 99.1 |

可使用循环次数作为 X 轴，放电比容量作为左侧 Y 轴，
库仑效率作为右侧 Y 轴。

## 📋 版本历史

| 版本 | 更新内容 |
|---|---|
| V1.0 | 手动输入与基础统计 |
| V1.1 | Excel 和 CSV 文件导入 |
| V1.2 | 自定义科研绘图与数据导出 |
| V1.3 | 使用说明与操作指南 |

## 🔒 数据安全

公开演示建议使用模拟数据。
涉及未公开科研成果及敏感实验数据时，请优先在本地运行。

图片与数据导出功能仍待进一步验证。

## 👨‍🔬 开发者

**陈泓宇**

储能科学与工程

研究与学习方向：

- 第一性原理计算
- QuantumATK 材料模拟
- 材料结构优化与电子性质分析
- Python 科研数据处理
- 科研数据可视化
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

# 设置网页信息
st.set_page_config(
    page_title="陈泓宇的科研工具",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 科研数据分析工具")
st.caption("陈泓宇 | 储能科学与工程 | V1.3")

# 使用说明折叠面板
with st.expander("📖 使用说明与操作指南", expanded=False):

    st.markdown("""
    ### 一、数据导入

    - 支持手动输入实验数据，使用英文逗号分隔。
    - 支持上传 Excel 和 CSV 文件。
    - 建议将第一行设置为数据列名称。

    ### 二、数据统计

    - 平均值
    - 最大值与最小值
    - 样本标准差
    - 有效数据数量

    ### 三、科研绘图

    - 支持自定义 X 轴和 Y 轴。
    - 支持多组实验数据对比。
    - 支持双 Y 轴绘图。
    - 支持调整颜色、线宽、坐标范围和刻度。

    ### 四、数据导出

    - PNG 高清图片
    - SVG 矢量图片
    - CSV 数据文件

    ### 五、应用信息

    开发者：陈泓宇

    专业：储能科学与工程

    [访问个人科研主页](https://chenhongyu-energy.github.io/)

    [查看项目源代码](https://github.com/chenhongyu-energy/research-data-tool)
    """)

    st.warning("请勿上传未经授权的科研数据及敏感信息。")

st.divider()

# 第一部分：选择数据来源
st.subheader("一、选择数据来源")

mode = st.radio(
    "请选择数据输入方式",
    ["手动输入", "上传 CSV 或 Excel 文件"],
    horizontal=True
)

data = None
column = "实验数据"

# 第二部分：手动输入
if mode == "手动输入":

    text = st.text_input(
        "请输入实验数据，使用逗号分隔",
        "95.2,96.8,97.5,98.1,96.3"
    )

    try:
        data = np.array([
            float(x.strip())
            for x in text.replace("，", ",").split(",")
        ])

        if not np.isfinite(data).all():
            raise ValueError

    except ValueError:
        st.error("请输入有效数字，并使用逗号分隔。")
        st.stop()

# 第三部分：上传文件
else:

    uploaded_file = st.file_uploader(
        "请选择实验数据文件",
        type=["csv", "xlsx"]
    )

    if uploaded_file is None:
        st.info("请先上传 CSV 或 Excel 文件。")
        st.stop()

    try:
        if uploaded_file.name.lower().endswith(".csv"):

            try:
                df = pd.read_csv(
                    uploaded_file,
                    encoding="utf-8-sig"
                )

            except UnicodeDecodeError:
                uploaded_file.seek(0)
                df = pd.read_csv(
                    uploaded_file,
                    encoding="gb18030"
                )

        else:
            df = pd.read_excel(
                uploaded_file,
                engine="openpyxl"
            )

    except Exception as e:
        st.error(f"文件读取失败：{e}")
        st.stop()

    st.success("文件读取成功！")

    st.subheader("原始数据预览")

    st.dataframe(df, hide_index=True)

    st.write(f"数据行数：{len(df)}")
    st.write(f"数据列数：{len(df.columns)}")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numeric_columns:
        st.warning("文件中没有可以分析的数值列。")
        st.stop()

    column = st.selectbox(
        "请选择需要分析的数据列",
        numeric_columns
    )

    values = df[column].to_numpy(
        dtype=float,
        na_value=np.nan
    )

    data = values[np.isfinite(values)]

    removed = len(values) - len(data)

    if removed > 0:
        st.warning(f"已排除 {removed} 个缺失或无效数值。")

    if len(data) == 0:
        st.error("所选列没有有效数据。")
        st.stop()

# 第四部分：统计分析
st.divider()

st.subheader("二、数据统计")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("平均值", f"{np.mean(data):.2f}")

col2.metric("最大值", f"{np.max(data):.2f}")

col3.metric("最小值", f"{np.min(data):.2f}")

col4.metric(
    "样本标准差",
    f"{np.std(data, ddof=1):.2f}"
    if len(data) > 1 else "数据不足"
)

col5.metric("数据数量", len(data))

# 第五部分：生成表格
st.subheader("三、实验数据表格")

result = pd.DataFrame({
    "数据序号": range(1, len(data) + 1),
    "数值": data
})

st.dataframe(result, hide_index=True)

# 第六部分：自定义科研绘图

st.divider()

st.subheader("四、自定义科研绘图")

st.markdown("#### 绘图参数设置")

col1, col2 = st.columns(2)

with col1:

    chart_type = st.selectbox(
        "选择图表类型",
        ["折线图", "散点图", "柱状图"]
    )

    chart_title = st.text_input(
        "图表标题",
        "电池循环性能曲线"
    )

    color = st.color_picker(
        "曲线颜色",
        "#2563EB"
    )

with col2:

    line_width = st.slider(
        "曲线宽度", 1, 10, 3
    )

    marker_size = st.slider(
        "数据点大小", 3, 20, 8
    )

    show_grid = st.checkbox(
        "显示网格线",
        value=True
    )

# 选择横纵坐标

from plotly.subplots import make_subplots

st.divider()

st.markdown("#### 坐标轴与数据设置")

# 准备绘图数据
if mode == "上传 CSV 或 Excel 文件":

    plot_df = df.copy()
    columns = numeric_columns

else:

    plot_df = pd.DataFrame({
        "实验次数": range(1, len(data) + 1),
        "实验数据": data
    })

    columns = plot_df.columns.tolist()

# 选择横坐标
x_column = st.selectbox(
    "选择 X 轴",
    columns
)

# 选择多条曲线
available_y = [
    c for c in columns if c != x_column
]

if not available_y:
    st.warning("至少需要两个数值列才能自定义横纵坐标。")
    st.stop()

y_columns = st.multiselect(
    "选择左侧 Y 轴（可以多选）",
    available_y,
    default=[available_y[0]]
)

if not y_columns:
    st.warning("请至少选择一个 Y 轴数据列。")
    st.stop()

# 双Y轴开关
dual_axis = st.checkbox("启用双 Y 轴")

right_column = None

if dual_axis:

    remaining = [
        c for c in available_y
        if c not in y_columns
    ]

    if remaining:

        right_column = st.selectbox(
            "选择右侧 Y 轴",
            remaining
        )

    else:

        st.warning("请为右侧 Y 轴保留一个数据列。")
        st.stop()

# 自定义坐标轴名称
st.markdown("#### 坐标轴名称")

col_a, col_b = st.columns(2)

with col_a:

    x_label = st.text_input(
        "X 轴名称",
        x_column
    )

with col_b:

    y_label = st.text_input(
        "左 Y 轴名称",
        "、".join(y_columns)
    )

if dual_axis:

    right_label = st.text_input(
        "右 Y 轴名称",
        right_column
    )

# 自定义坐标轴范围
st.markdown("#### 坐标轴范围与刻度")

custom_range = st.checkbox(
    "手动设置坐标轴范围和刻度"
)

# 坐标轴设置函数
def axis_settings(label, values, key):

    valid = pd.to_numeric(
        values, errors="coerce"
    ).dropna()

    valid = valid[np.isfinite(valid)]

    if valid.empty:
        st.error(f"{label}没有有效数据。")
        st.stop()

    low = float(valid.min())
    high = float(valid.max())

    if low == high:
        low -= 1
        high += 1

    st.write(label)

    a, b, c = st.columns(3)

    with a:
        minimum = st.number_input(
            "最小值",
            value=low,
            key=key + "_min",
            format="%.4f"
        )

    with b:
        maximum = st.number_input(
            "最大值",
            value=high,
            key=key + "_max",
            format="%.4f"
        )

    with c:
        interval = st.number_input(
            "刻度间距",
            value=(high - low) / 5,
            key=key + "_step",
            format="%.4f"
        )

    if minimum >= maximum:
        st.error("最小值必须小于最大值。")
        st.stop()

    if interval <= 0:
        st.error("刻度间距必须大于零。")
        st.stop()

    if (maximum - minimum) / interval > 500:
        st.error("刻度过于密集，请增大刻度间距。")
        st.stop()

    return dict(
        range=[minimum, maximum],
        dtick=interval,
        tick0=minimum
    )

x_settings = {}
y_settings = {}
right_settings = {}

if custom_range:

    x_settings = axis_settings(
        "X 轴",
        plot_df[x_column],
        "x_" + x_column
    )

    y_settings = axis_settings(
        "左 Y 轴",
        pd.concat([
            plot_df[c] for c in y_columns
        ]),
        "y_" + str(y_columns)
    )

    if dual_axis:

        right_settings = axis_settings(
            "右 Y 轴",
            plot_df[right_column],
            "right_" + right_column
        )

# 创建绘图画布
fig = make_subplots(
    specs=[[{"secondary_y": True}]]
) if dual_axis else go.Figure()

# 设置曲线配色
colors = [
    color,
    "#DC2626",
    "#059669",
    "#9333EA",
    "#EA580C",
    "#0891B2"
]

# 添加曲线的函数
def create_trace(column_name, trace_color):

    x_values = plot_df[x_column]
    y_values = plot_df[column_name]

    if chart_type == "柱状图":

        return go.Bar(
            x=x_values,
            y=y_values,
            name=column_name,
            marker_color=trace_color
        )

    return go.Scatter(
        x=x_values,
        y=y_values,
        name=column_name,
        mode=(
            "lines+markers"
            if chart_type == "折线图"
            else "markers"
        ),
        line=dict(
            color=trace_color,
            width=line_width
        ),
        marker=dict(
            color=trace_color,
            size=marker_size
        )
    )

# 绘制左侧Y轴曲线
for i, name in enumerate(y_columns):

    trace = create_trace(
        name,
        colors[i % len(colors)]
    )

    if dual_axis:
        fig.add_trace(trace, secondary_y=False)
    else:
        fig.add_trace(trace)

# 绘制右侧Y轴曲线
if dual_axis:

    right_color = st.color_picker(
        "右侧 Y 轴曲线颜色",
        "#E11D48"
    )

    fig.add_trace(
        create_trace(right_column, right_color),
        secondary_y=True
    )

# 设置图表整体样式
fig.update_layout(
    title=chart_title,
    title_x=0.5,
    template="plotly_white",
    height=650,

    font=dict(
        family="Microsoft YaHei",
        size=16,
        color="black"
    ),

    plot_bgcolor="white",
    paper_bgcolor="white",

    hovermode="x unified",

    legend=dict(
        orientation="h",
        x=0.5,
        xanchor="center",
        y=1.08
    ),

    margin=dict(t=130),
    barmode="group"
)

# 横坐标设置
fig.update_xaxes(
    title_text=x_label,
    showgrid=show_grid,
    showline=True,
    linewidth=2,
    linecolor="black",
    mirror=True,
    ticks="inside",
    **x_settings
)

# 左侧纵坐标设置
left_style = dict(
    title_text=y_label,
    showgrid=show_grid,
    showline=True,
    linewidth=2,
    linecolor="black",
    mirror=not dual_axis,
    ticks="inside",
    **y_settings
)

if dual_axis:

    fig.update_yaxes(
        secondary_y=False,
        **left_style
    )

    fig.update_yaxes(
        title_text=right_label,
        secondary_y=True,
        showgrid=False,
        showline=True,
        linewidth=2,
        ticks="inside",
        color=right_color,
        **right_settings
    )

else:

    fig.update_yaxes(**left_style)

# 在网页中显示图表
st.divider()

st.subheader("五、科研图表预览")

st.plotly_chart(
    fig,
    theme=None,
    width="stretch"
)

# 文件导出
st.divider()

st.subheader("六、图片与数据导出")

# 导出选中的数据
export_columns = [x_column] + y_columns

if dual_axis:
    export_columns.append(right_column)

export_df = plot_df[export_columns]

csv_data = export_df.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="📊 下载绘图数据 CSV",
    data=csv_data,
    file_name="research_data.csv",
    mime="text/csv"
)

# 选择图片格式
image_format = st.radio(
    "选择图片格式",
    ["PNG", "SVG"],
    horizontal=True
)

# 生成高清图片
if st.button("生成科研图片"):

    try:

        with st.spinner("正在生成科研图片..."):

            image_data = fig.to_image(
                format=image_format.lower(),
                width=1000,
                height=700,
                scale=4 if image_format == "PNG" else 1
            )

        st.download_button(
            label="📥 下载科研图片",
            data=image_data,
            file_name=(
                "research_figure."
                + image_format.lower()
            ),
            mime=(
                "image/png"
                if image_format == "PNG"
                else "image/svg+xml"
            ),
            on_click="ignore"
        )

    except Exception as e:

        st.error(f"图片生成失败：{e}")

st.divider()

st.caption("科研数据分析工具 V1.3 | 陈泓宇")
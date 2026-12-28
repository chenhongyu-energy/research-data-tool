import streamlit as st
import numpy as np
import pandas as pd

# 设置网页信息
st.set_page_config(
    page_title="陈泓宇的科研工具",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 科研数据分析工具")
st.caption("陈泓宇 | 储能科学与工程 | V1.1")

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

# 第六部分：绘制曲线
st.subheader("四、实验数据曲线")

st.write(f"当前分析项目：{column}")

st.line_chart(
    result,
    x="数据序号",
    y="数值"
)

st.divider()

st.caption("科研数据分析工具 V1.1 | 陈泓宇")
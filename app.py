import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="陈泓宇的科研工具",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 科研数据分析工具")
st.caption("陈泓宇 | 储能科学与工程 | V1.0")

st.divider()

st.subheader("一、输入实验数据")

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

    st.subheader("二、数据统计")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("平均值", f"{np.mean(data):.2f}")
    col2.metric("最大值", f"{np.max(data):.2f}")
    col3.metric("最小值", f"{np.min(data):.2f}")
    col4.metric("数据数量", len(data))

    st.subheader("三、实验数据表格")

    df = pd.DataFrame({
        "实验次数": range(1, len(data) + 1),
        "实验数据": data
    })

    st.dataframe(df, hide_index=True)

    st.subheader("四、实验数据曲线")

    st.line_chart(df, x="实验次数", y="实验数据")

except ValueError:
    st.error("请输入有效数字，并使用逗号分隔。")
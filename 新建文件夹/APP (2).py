import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# ----------------
# 1. 数据读取
# ----------------
@st.cache_data
def load_data():
    # 相对路径，和 app04.py 放在同一目录下
    df = pd.read_csv("begin.csv")
    return df

df = load_data()

# ----------------
# 2. 页面标题
# ----------------
st.title("📊 效能引擎：新质生产力导航平台  policy_x2025@superb")
st.write("输入城市，查看指标趋势、政策年份，并进行对比分析。")

# ----------------
# 3. 城市输入框
# ----------------
city = st.text_input("请输入一个城市名称，例如 '西安' 或 '西安市'：")

if city:
    # 兼容“西安”和“西安市”
    city = city.replace("市", "")
    city_data = df[df["city"].str.replace("市", "") == city]

    if not city_data.empty:
        # 找政策实施年
        policy_year = city_data.loc[city_data["first_did"] == 1, "year"]
        if not policy_year.empty:
            st.info(f"📌 {city} 的政策实施年份：{policy_year.values[0]} 年")
        
        # 趋势图
        st.write(f"### {city} 的新质生产力指标趋势 (Score1)")
        fig, ax = plt.subplots()
        ax.plot(city_data["year"], city_data["Score1"], marker="o")
        ax.set_xlim(2015, 2022)  # 固定横坐标
        ax.set_xlabel("年份")
        ax.set_ylabel("Score1")
        ax.set_title(f"{city} Score1 趋势")
        st.pyplot(fig)

        # 数据表格
        st.dataframe(city_data)

    else:
        st.warning("数据库中没有找到该城市，请检查拼写。")

# ----------------
# 4. 城市对比
# ----------------
st.write("---")
st.subheader("城市对比")

city1 = st.text_input("请输入第一个城市名称：")
city2 = st.text_input("请输入第二个城市名称：")

if city1 and city2:
    city1 = city1.replace("市", "")
    city2 = city2.replace("市", "")
    city1_data = df[df["city"].str.replace("市", "") == city1]
    city2_data = df[df["city"].str.replace("市", "") == city2]

    if not city1_data.empty and not city2_data.empty:
        st.write(f"### {city1} vs {city2} 的 Score1 对比")
        fig, ax = plt.subplots()
        ax.plot(city1_data["year"], city1_data["Score1"], marker="o", label=city1)
        ax.plot(city2_data["year"], city2_data["Score1"], marker="o", label=city2)
        ax.set_xlim(2015, 2022)
        ax.set_xlabel("年份")
        ax.set_ylabel("Score1")
        ax.legend()
        st.pyplot(fig)
    else:
        st.warning("有城市没找到，请检查输入。")

# ----------------
# 5. 雷达图（指标对比）
# ----------------
st.write("---")
st.subheader("雷达图指标分析")

city_radar = st.selectbox("请选择城市：", df["city"].unique())
year_radar = st.selectbox("请选择年份：", sorted(df["year"].unique()))

radar_data = df[(df["city"] == city_radar) & (df["year"] == year_radar)]
if not radar_data.empty:
    metrics = ["edu_1_w_score","entre_1_w_score","pgdp_1_w_score","patent_1_w_score",
               "inno_1_w_score","comp_1_w_score","digi_1_w_score","co2_1_w_score",
               "so2_1_w_score","ai_1_w_score","agri_1_w_score","net_1_w_score",
               "ene_1_w_score"]
    values = radar_data[metrics].values.flatten().tolist()

    radar_df = pd.DataFrame(dict(
        r = values,
        theta = metrics
    ))

    fig = px.line_polar(radar_df, r='r', theta='theta', line_close=True)
    fig.update_traces(fill='toself')
    st.plotly_chart(fig)
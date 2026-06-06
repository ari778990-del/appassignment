import math

import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="도형 내각 합 시뮬레이터", layout="centered")

st.title("✏️ 도형 내각의 합 시각화")
st.write(
    "삼각형, 사각형, 오각형의 내각 합이 항상 일정하다는 걸 직접 슬라이더로 확인해보세요. "
    "사용자가 각도를 바꾸면 마지막 각도가 자동 계산되며, 합이 계속 일정하게 유지됩니다."
)

polygon_name = st.selectbox(
    "도형 선택",
    ("삼각형", "사각형", "오각형"),
    format_func=lambda x: x,
)

polygon_map = {
    "삼각형": 3,
    "사각형": 4,
    "오각형": 5,
}

n = polygon_map[polygon_name]
total_sum = (n - 2) * 180

st.markdown(f"### {polygon_name}의 내각 합 = **{total_sum}°**")

st.write(
    "다음 슬라이더로 각도를 조절하면 마지막 각도가 자동 계산됩니다. "
    "사각형과 오각형에서는 대각선을 보여줘서 삼각형으로 분해하는 모습을 확인할 수 있어요."
)

angle_values = []
for i in range(n - 1):
    default = total_sum // n
    angle = st.slider(
        f"{i + 1}번째 각도 (°)",
        min_value=10,
        max_value=170,
        value=int(default),
        step=1,
        key=f"angle_{n}_{i}",
    )
    angle_values.append(angle)

last_angle = total_sum - sum(angle_values)
angle_values.append(last_angle)

col1, col2 = st.columns([1, 1])
with col1:
    st.subheader("각도 정보")
    for idx, angle in enumerate(angle_values, start=1):
        if idx == n:
            label = f"마지막 {idx}번째 각도"
        else:
            label = f"{idx}번째 각도"
        st.write(f"- {label}: **{angle}°**")

    if last_angle <= 0 or last_angle >= 180:
        st.error(
            "슬라이더 값 합계가 너무 커서 마지막 각도가 유효한 범위(0° < 각도 < 180°)를 벗어났습니다. "
            "다시 조정해주세요."
        )
    else:
        st.success(f"내각 합: **{sum(angle_values)}°** (항상 {total_sum}°입니다!)")

with col2:
    st.subheader("도형 모양 미리보기")

    average_angle = total_sum / n
    radii = [1 + 0.3 * (angle - average_angle) / average_angle for angle in angle_values]
    theta = [2 * math.pi * i / n for i in range(n)]
    coords = [(radii[i] * math.cos(theta[i]), radii[i] * math.sin(theta[i])) for i in range(n)]
    xs, ys = zip(*coords)

    fig, ax = plt.subplots(figsize=(5, 5))
    polygon = plt.Polygon(coords, closed=True, edgecolor="#2c7fb8", facecolor="#d7ebf7", linewidth=2)
    ax.add_patch(polygon)
    ax.plot(xs + (xs[0],), ys + (ys[0],), color="#2c7fb8", linewidth=2)

    diagonal_pairs = []
    # 사용자 요청: 사각형은 V2-V4, 오각형은 V2-V4 및 V2-V5 연결
    if n == 4:
        diagonal_pairs = [(1, 3)]  # V2(인덱스1) - V4(인덱스3)
    elif n == 5:
        diagonal_pairs = [(1, 3), (1, 4)]  # V2-V4, V2-V5

    for i, j in diagonal_pairs:
        ax.plot(
            [coords[i][0], coords[j][0]],
            [coords[i][1], coords[j][1]],
            color="#d62728",
            linewidth=1.8,
            linestyle="--",
        )

    ax.set_aspect("equal")
    ax.axis("off")

    for i, (x, y) in enumerate(coords):
        angle = angle_values[i]
        dx = 0.15 * math.cos(theta[i])
        dy = 0.15 * math.sin(theta[i])
        ax.text(x + dx, y + dy, f"{angle}°", ha="center", va="center", fontsize=11, fontweight="bold")
        ax.text(x * 0.8, y * 0.8, f"V{i+1}", ha="center", va="center", fontsize=9, color="#444444")

    title_extra = ""
    if diagonal_pairs:
        title_extra = f" — 대각선으로 삼각형 {n - 2}개 분해"
    ax.set_title(f"{polygon_name} 예시 모양{title_extra}", fontsize=14)
    st.pyplot(fig)

st.markdown(
    "---\n"
    f"### 어떻게 계산하나요?\n"
    f"{polygon_name}의 내각 합 공식: **(n - 2) × 180° = {n - 2} × 180° = {total_sum}°**\n"
    "\n"
    "- 삼각형: 180°\n"
    "- 사각형: 360°\n"
    "- 오각형: 540°\n"
    "\n"
    "슬라이더로 1~n-1번째 각도를 조절하면 마지막 각도가 자동으로 보정되어 합이 항상 일정하게 유지됩니다."
)

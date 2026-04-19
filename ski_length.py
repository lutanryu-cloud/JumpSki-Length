import streamlit as st

# タイトル
st.title("ジャンプ板長さ計算")
st.write("数値を入力して計算ボタンを押してください。")

# 入力エリア（サイドバーに置くことも可能）
col1, col2 = st.columns(2)
with col1:
    height = st.number_input("身長(cm)", value=0.0)
with col2:
    weight = st.number_input("体重(kg)", value=0.0)

# 計算ロジック（ここを好きな計算に書き換える）
operation = st.selectbox("計算方法", ["適正値計算", '前ビンディング位置'])

if st.button("計算する"):
    if operation == "適正値計算":
        BMI = weight / (height / 100) ** 2
        if (21. - BMI) <= 0.0: 
            result = 1.45 * height
        else:
            BMI_diff = (21. - BMI)// 0.5
            result = (1.45 - BMI_diff * 0.02) * height
        st.success(f"適正値 (cm): {result:.2f}")

    if operation == "前ビンディング位置":
        BMI = weight / (height / 100) ** 2
        if (21. - BMI) <= 0.0: 
            result = 1.45 * height * 0.57
        else:
            BMI_diff = (21. - BMI)// 0.5
            result = (1.45 - BMI_diff * 0.02) * height * 0.57
        st.success(f"トップからの最大長さ (cm): {result:.2f}")

    # 結果の表示
        # st.success(f"適正値 (cm): {result:.2f}")
    
        # st.success(f"トップからの最大長さ (cm): {result:.2f}")
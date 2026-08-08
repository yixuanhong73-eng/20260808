import numpy as np
import pandas as pd
import streamlit as st

st.title('大標題')
st.write("一般文字")
st.write("### 第三大標題")

a = np.array([10,20,30,40,50])
st.write(a)
b = pd.DataFrame({
    "no":[1,2,3,4,5],
    'age':[11,12,13,14,15]
})
st.write(b)

c1 = st.checkbox("加糖?")
if c1:
    st.info("加糖")
else:
    st.info("不加糖")

r = st.radio("請選擇性別",["男","女",'不知'])
st.info(r)

s = st.selectbox('請選擇城市',['台北','台中','台南'])
st.info(s)

int1, int2, int3 =st.columns(3)
with int1:
    n1 = st.number_input("請輸入文本1")
with int2:
    n2 = st.number_input("請輸入文本2")
with int3:
    rn = st.radio('請選擇符號',['+','-','*','/'] )
    d = 0
    if rn == '+':
        d = n1+n2
    elif rn == '-':
        d = n1-n2
    elif rn == '*':
        d = n1*n2
    elif rn == "/":
        d = n1/n2
st.info(d)
#滑桿
s100 = st.slider("請選擇數字",1.0, 20.0, step=0.1, value=10.0)
st.info(s100)


#按鈕
if st.button("確定"):
    st.info("OK")

import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
import time


st.title('プログレスバーの表示')

st.write('interactive widgets')

'start!'

latest_iteration = st.empty()

bar = st.progress(0)

for i in range(100):
    latest_iteration.text(f'Iteration{i + 1}')
    bar.progress(i + 1)
    time.sleep(0.1)

'Done!!!'



left_column, right_column = st.columns(2)

button = left_column.button('右カラムに文字を表示')

if button:

    right_column.write('ここは右カラムです')


expander1 = st.expander('問合せ１')

expander1.write('問い合わせ１の回答')

expander2 = st.expander('問合せ２')

expander2.write('問い合わせ２の回答')

expander3 = st.expander('問合せ３')

expander3.write('問い合わせ３の回答')



#text = st.text_input('あなたの趣味を教えてください。',)
#'あなたの趣味:',text
#condition = st.slider('あなたの今の調子は？', 0, 100, 50)
#'コンディション:',condition

#if st.checkbox('show image'):
#    img=Image.open('YUKIO.jpg')
#    st.image(img, caption='土方幸男', width=300)



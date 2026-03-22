### Streamlit (deployment Phase)
### Our objective: the prediction of exam score 

import pandas as pd
import os
import numpy as np
import streamlit as st    ## Streamlit run app.py

#### Loading of file in streamlit 
import joblib
st.markdown("""<h2 style='color: #4CAF50; font-family: Arial; text-align: center;'> feature_eng_data
</h2>""", unsafe_allow_html=True)

df=pd.read_csv('../data/feature eng data/feature_eng_data.csv')

box_11, box_12,box_13,box_14 = st.columns(4)

gender=box_11.selectbox('Gender', options=df['gender'].unique())

course=box_12.selectbox('course', options=df['course'].unique())

class_attendance=box_13.selectbox('class_attendance', options=df['class_attendance'].unique())

Study_hours= box_14.slider('Study Hours',
          min_value=df['study_hours'].min(),
          max_value=df['study_hours'].max())


box_21, box_22, box_23,box_24=st.columns(4)

sleep_hours =course=box_21.slider('sleep_hours',
            min_value=df['sleep_hours'].min(),
          max_value=df['sleep_hours'].max())

sleep_quality =course=box_22.selectbox('sleep_quality', options=df['sleep_quality'].unique())
facility_rating =course=box_23.selectbox('facility_rating', options=df['facility_rating'].unique())

exam_score=box_24.slider('exam_score',
         min_value=df['exam_score'].min(),
          max_value=df['exam_score'].max())


st.markdown("""<h2 style='color: black; font-family: Arial; text-align: center;'> Insurance data
</h2>""", unsafe_allow_html=True)


df=pd.read_csv('../data/feature eng data/insurance_data.csv')

box_5, box_6,box_7,box_8 = st.columns(4)

gender_Insurance=box_5.selectbox ('sex', options=df['sex'].unique())

Age=box_6.selectbox ('Age', options=df['age'].unique())

BMI=box_7.selectbox ('BMI', options=df['bmi'].unique())

Children=box_8.selectbox ('children', options=df['children'].unique())
import streamlit as st
import pandas as pd
import pickle as pk

model = pk.load(open('model.pk1','rb'))
scaler = pk.load(open('scaler.pk2','rb'))

st.header("LOAN PRETICTION APPLICTION")

no_of_dep=st.slider("CHOOSE THE DEPENDENT",0,5)

educ=st.selectbox("CHOOSE EDUCATION",['GRATUATE','NOT GRADUATE'])

self_emp=st.selectbox("SELF EMPLOYED",['YES','NO'])

income=st.slider("CHOOSE ANNUAL INCOME",0,10000000)

loan_amt=st.slider("CHOOSE LOAN AMOUNT",0,10000000)

loan_dur=st.slider("CHOOSE LOAN DURATION",0,20)

cibi=st.slider("CHOOSE CIVIL SCORE",0,1000)

aset=st.slider("CHOOSE ASSESTS",0,10000000)


if educ=="GRATUATE":
    educ_s=1
else:
    educ_s=0

if self_emp=="YES":
    emp_s=1
else:
    emp_s=0 
if st.button("predict"):
    pre_data=pd.DataFrame([[no_of_dep,educ_s,emp_s,income,loan_amt,loan_dur,cibi,aset]],
                      columns=['no_of_dependents','education','self_employed','income_annum','loan_amount','loan_term','cibil_score','asset'])
    pre_data=scaler.transform(pre_data)

    predict = model.predict(pre_data)
    if predict[0]==1:
        st.markdown('loan is approved')
    else:
        st.markdown('loan isrejection')
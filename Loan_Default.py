import streamlit as st
import pandas  as pd
import matplotlib.pyplot as plt # type: ignore
import seaborn as sns


df=pd.read_csv('loan_data.csv')
def purpose_details(purpose):
   st.title(purpose)
   pur=df[df['purpose'].str.contains(purpose)]
   
   purs=pur.groupby(['purpose','not.fully.paid']).size()
   
   fig, ax = plt.subplots()
   purs.plot(kind='pie',subplots=True,autopct='%1.1f%%')
   ax.set_title('total loan paid/defaulters')
   st.pyplot(fig)
   fig_1,ax_1=plt.subplots(1,2,figsize=(10,8))
   value_1=df[df['not.fully.paid']==1]
   value_2=df[df['not.fully.paid']==0]

   ax_1[0].scatter(value_1['log.annual.inc'],value_1['fico'],color="red")
   ax_1[0].set_title("default")
   ax_1[1].scatter(value_2['log.annual.inc'],value_2['fico'],color="blue")
   ax_1[1].set_title("paid")
   st.pyplot(fig_1)
   fig_2,ax_2=plt.subplots()
   sns.boxplot(x='not.fully.paid',y='fico',data=df,ax=ax_2)
   st.pyplot(fig_2)
  
st.sidebar.title('Loan Defaultor Analysis')
options=st.sidebar.selectbox('Select',['Overview','Loan Purpose'])

if options == 'Overview':
  st.title("An Overview")
  count_purpose=df['purpose'].value_counts()
  
  fig_3,ax_3=plt.subplots()
  plt.pie(count_purpose,labels=count_purpose.index,autopct= '%1.1f%%')
  st.pyplot(fig_3)

  fig_4,ax_4=plt.subplots()
  df.groupby(['purpose','not.fully.paid']).size().unstack().plot(kind='bar',ax=ax_4)
  st.pyplot(fig_4)

  fig_5,ax_5=plt.subplots()
  default_purposes=df.groupby('purpose')['not.fully.paid'].mean()
  plt.pie(default_purposes,labels=default_purposes.index,autopct='%1.1f%%')
  st.pyplot(fig_5)

  fig_6,ax_6=plt.subplots()
  ax_6.scatter(df['log.annual.inc'],df['fico'])
  plt.xlabel("Income")
  plt.ylabel("Credit Score")
  st.pyplot(fig_6)
  fig_7,ax_7=plt.subplots()
  sns.boxplot(x='not.fully.paid',y='fico',data=df,ax=ax_7)
  st.pyplot(fig_7)

   


  

elif options == 'Loan Purpose':
   
   option_2=st.sidebar.selectbox('Choose Purpose of Loan',sorted(df['purpose'].unique().tolist()))
   button_1=st.sidebar.button('Select')
   if button_1:
      purpose_details(option_2)

  

#!/usr/bin/env python
# coding: utf-8

# In[8]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# In[9]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (1).zip")


# In[10]:


df.head()


# In[11]:


df.shape


# In[12]:


df.info


# In[ ]:





# In[13]:


df.isnull().sum()


# plt.figure(figsize=(8,5))
# 
# sns.histplot(df['review_length'], bins=50, kde=True)
# 
# plt.title("Distribution of Movie Review Length")
# plt.xlabel("Number of Words")
# plt.ylabel("Frequency")
# 
# plt.show()

# In[ ]:





# In[18]:


import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
sns.countplot(data=df,x='sentiment')
plt.title("distribution of movie")
plt.xlabel("sentiment")
plt.ylabel("no of revies")
plt.show()


# In[19]:


df['review_length']=df['review'].apply(lambda x:len(x.split()))


# In[ ]:


plt.figure(figsize=(8,5))
sns.boxplot(data=df,x="sentiment",y="review_length")
plt.title("max heart rate vs disease")
plt.xlabel("heart disease (0=no,1=yes)")
plt.ylabel("Max heart rate")
plt.show()


# In[20]:


plt.figure(figsize=(7,5))

sns.boxplot(data=df, x='sentiment', y='review_length')

plt.title("Review Length by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Words")

plt.show()


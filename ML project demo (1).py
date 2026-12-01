#!/usr/bin/env python
# coding: utf-8

# In[22]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive.zip")
df.head()


# In[21]:


df.describe()


# In[23]:


df.info()


# In[24]:


df.isnull().sum()


# In[26]:


df.shape


# In[32]:


sns.barplot(data=df,x='failures',y='G3')


# In[30]:


sns.scatterplot(data=df,x='absences',y='G3')


# In[27]:


plt.figure(figsize=(12,8))
sns.heatmap(df.corr(numeric_only=True),
           annot=True,cmap="coolwarm")
plt.title("correlation Heatmap")
plt.show()


# In[28]:


sns.histplot(df["G3"],kde=True)
plt.title("Student Final Grade Distribution")
plt.show()


# In[29]:


df.select_dtypes(include="object").columns


# In[ ]:





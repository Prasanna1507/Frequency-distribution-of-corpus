#!/usr/bin/env python
# coding: utf-8

# # Mini project-1
# ## Group-11

# In[1]:


#Importing necessary packages

import os
import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords


# In[2]:


#Shorter list of Stopwords
stop_words_short = set(stopwords.words('english'))


# In[3]:


#This is a long list of stopwords. 

import requests
#stopwords_list = requests.get("https://gist.githubusercontent.com/rg089/35e00abf8941d72d419224cfd5b5925d/raw/12d899b70156fd0041fa9778d657330b024b959c/stopwords.txt").content
#stop_words= set(stopwords_list.decode().splitlines()) 
stop_words=stop_words_short
print(len(sorted(stop_words)))


# In[4]:


stop_words


# In[5]:


#Defining the choice of stemmer 
stemmer = PorterStemmer()


# In[6]:


corpus_path = r"Corpus1"
corpus2_path = r"Corpus2"


# ## Getting Corpus 1 with encoding as utf-8 and preprocessing the corpus

# In[7]:


import os
import re
from collections import Counter

stop_words_in_cp1=[]

#This function takes in the directory path, stopwordsInclusion , set of stop words and the K top words. 
def get_word_distribution(directory_path,stopWordsExcluded, stop_words, k=None):
    word_counter = Counter()
    for filename in os.listdir(directory_path):
        if filename.endswith('.txt'):
            file_path = os.path.join(directory_path, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
                # Remove html tags
                text = re.sub(r'<[^>]+>', '', text)

                # Remove special characters and punctuation
                text = re.sub(r'[^\w\s]', '', text)

                # Remove digits
                text = re.sub(r'\w*\d\w*', '', text)

                # Remove extra white space
                text = re.sub(r'\s+', ' ', text).strip()
                # tokenization
                words = word_tokenize(text)
                stop_words_in_cp1 = [w for w in words if w.lower() in stop_words]
                if(stopWordsExcluded):
                    words = [w for w in words if not w.lower() in stop_words]
                stemmed_words = [stemmer.stem(word) for word in words]
                word_counter.update(stemmed_words)
    if k is not None:
        return word_counter.most_common(k)
    else:
        return word_counter.most_common()


# ### Fetching my stop words to the txt files from corpus 1 and corpus 2

# In[8]:


def fetch_my_stop_words(directory_path, stop_words):
    stop_words_in_corpus = []
    for filename in os.listdir(directory_path):
        if filename.endswith('.txt'):
            file_path = os.path.join(directory_path, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
                words = re.findall(r'\b\w+\b', text.lower())  # Convert to lowercase here
                stop_words_in_cp1 = [w for w in words if w in stop_words]
                stop_words_in_corpus.extend(stop_words_in_cp1)
    return stop_words_in_corpus


# File for stop words in corpus 1

# In[9]:


my_s = fetch_my_stop_words(corpus_path,stop_words)
final_stop_cp1 = set(my_s)
print(len(final_stop_cp1))
output_file = "stop_words_cp1.txt"
with open(output_file, "w") as file:
    for(i,word) in enumerate(final_stop_cp1,1):
        file.write(f"{i} {word}\n")


# File for stop words in corpus 2

# In[10]:


my_s2 = fetch_my_stop_words(corpus2_path,stop_words)
final_stop_cp2 = set(my_s2)
print(len(final_stop_cp2))
output_file = "stop_words_cp2.txt"
with open(output_file, "w") as file:
    for(i,word) in enumerate(final_stop_cp2,1):
        file.write(f"{i} {word}\n")


# File for for stop files in both the files together

# In[11]:


corpus_stop_words = final_stop_cp1.union(final_stop_cp2)

print(len(corpus_stop_words))

output_file = "/Users/jaswanthiboyapati/Downloads/corpus_stop_words.txt"
with open(output_file, "w") as file:
    unique_words = set()
    for (i, word) in enumerate(corpus_stop_words, 1):
        # Check if the word is unique before writing it to the file
        if word not in unique_words:
            unique_words.add(word)
            file.write(f"{i} {word}\n")


# ## Top 30 words for corpus 1 without removing any stopwords.

# In[12]:


k = 30
word_distribution = get_word_distribution(corpus_path,False, stop_words, k=k)
top_words = []
for word, count in word_distribution:
    top_words.append(word)
    print(f"{word}: {count}")


# In[13]:


k = 20
word_distribution = get_word_distribution(corpus_path,False, stop_words, k=k)
top_words = []
for word, count in word_distribution:
    top_words.append(word)
    print(f"{word}: {count}")


# ### with k at 50

# In[14]:


k = 50
word_distribution = get_word_distribution(corpus_path,False, stop_words, k=k)
top_words = []
for word, count in word_distribution:
    top_words.append(word)
    print(f"{word}: {count}")


# ## Top 30 For corpus 1 Words after removing the stop words. 

# In[15]:


k=30


word_distribution = get_word_distribution(corpus_path, True, stop_words, k=k)
corpus1_top_words = []
for word, count in word_distribution:
        corpus1_top_words.append(word)
        print(f"{word}: {count}")
    


# ### With k at 10,50 

# In[16]:


k=[10,50]

for i in k:
    word_distribution = get_word_distribution(corpus_path, True, stop_words, k=i)
    corpus1_top_words = []
    print(f"WITH K AT {i}")
    for word, count in word_distribution:
        corpus1_top_words.append(word)
        print(f"{word}: {count}")
    print("-----------------")
    


# In[17]:


len(corpus1_top_words)


# In[18]:


#!pip install wordcloud


# # Visualisation Using wordcloud for corpus 1

# In[19]:


from wordcloud import WordCloud
import matplotlib.pyplot as plt


# In[ ]:





# In[20]:


#Plotted a wordcloud for understanding context of the data once we remove the stop words.

from wordcloud import WordCloud
import matplotlib.pyplot as plt

word_string = ' '.join(corpus1_top_words)
wordcloud = WordCloud(width=400, height=400, background_color='white', min_font_size=10).generate(word_string)

plt.figure(figsize=(6, 6), facecolor=None)
plt.imshow(wordcloud)
plt.axis("off")
plt.tight_layout(pad=0)
plt.show()


# In[21]:


#Getting Corpus 2 with encoding as utf-8


# In[22]:


# #This function takes in the directory path, stopwordsInclusion , set of stop words and the K top words. 
# def get_word_distribution(directory_path,stopWordsExcluded, stop_words, k=None):
#     word_counter = Counter()
#     for filename in os.listdir(directory_path):
#         if filename.endswith('.txt'):
#             file_path = os.path.join(directory_path, filename)
#             with open(file_path, 'r', encoding='utf-8') as file:
#                 text = file.read()
#                 words = re.findall(r'\b\w+\b', text)
#                 if(stopWordsExcluded):
#                     words = [w for w in words if not w.lower() in stop_words]
#                 stemmed_words = [stemmer.stem(word) for word in words]
#                 word_counter.update(stemmed_words)
#     if k is not None:
#         return word_counter.most_common(k)
#     else:
#         return word_counter.most_common()


# ## Top 30 words for corpus 2 without removing the stop words. 

# In[23]:


corpus2_path = r"Corpus2"
#k = 30
word_distribution = get_word_distribution(corpus2_path, False, stop_words, 30)
for word, count in word_distribution:
    print(f"{word}: {count}")


# ### with k at 20:

# In[24]:


corpus2_path = r"Corpus2"
#k = 30
word_distribution = get_word_distribution(corpus2_path, False, stop_words, 20)
for word, count in word_distribution:
    print(f"{word}: {count}")


# ### with k at 50: 

# In[25]:


corpus2_path = r"Corpus2"
#k = 30
word_distribution = get_word_distribution(corpus2_path, False, stop_words, 50)
for word, count in word_distribution:
    print(f"{word}: {count}")


# ## Top 30 words of corpus 2 after removing the stop words

# In[26]:


corpus2_path = r"Corpus2"
k = 30
word_distribution = get_word_distribution(corpus2_path, True, stop_words, k=k)
corpus2_top_words = []
for word, count in word_distribution:
    corpus2_top_words.append(word)
    print(f"{word}: {count}")


# ### With k at 50

# In[27]:


corpus2_path = r"Corpus2"
k = 50
word_distribution = get_word_distribution(corpus2_path, True, stop_words, k=k)
corpus2_top_words = []
for word, count in word_distribution:
    corpus2_top_words.append(word)
    print(f"{word}: {count}")


# # Visualisation using word cloud for corpus 2

# In[28]:


word_string = ' '.join(corpus2_top_words)
wordcloud = WordCloud(width=800, height=800, background_color='white', min_font_size=10).generate(word_string)

plt.figure(figsize=(6, 6), facecolor=None)
plt.imshow(wordcloud)
plt.axis("off")
plt.tight_layout(pad=0)
plt.show()


# # BIGRAMS

# ## BiGrams for Corpus 1

# In[29]:


#Bigrams for corpus 1 
encoding = 'unicode-escape'
def compute_bigrams(corpus_dir,encoding, stopWordsExcluded):
    bigrams = Counter()
    for filename in os.listdir(corpus_dir):
        if filename.endswith('.txt'):
            with open(os.path.join(corpus_dir, filename), 'r', encoding=encoding) as f:
                text = f.read()
                words = text.split()
                if(stopWordsExcluded):
                    words = [w for w in words if not w.lower() in stop_words]
                file_bigrams = zip(words, words[1:])
                bigrams.update(file_bigrams)
    return bigrams


# ### BiGrams for Corpus 1-Without removing stop words

# In[30]:


bigrams = compute_bigrams(corpus_path, encoding, False)
for word_pair, count in bigrams.most_common(20):
    print(f"{word_pair}: {count}")


# with k at 50:

# In[31]:


bigrams = compute_bigrams(corpus_path, encoding, False)
for word_pair, count in bigrams.most_common(50):
    print(f"{word_pair}: {count}")


# ### BiGrams for Corpus 1 -After removing stop words 

# In[32]:


bigrams = compute_bigrams(corpus_path, encoding,True)
for word_pair, count in bigrams.most_common(20):
    print(f"{word_pair}: {count}")


# ### with k at 50:

# In[33]:


bigrams = compute_bigrams(corpus_path, encoding,True)
for word_pair, count in bigrams.most_common(50):
    print(f"{word_pair}: {count}")


# ## Bigrams for Corpus2

# ### BiGrams for Corpus 2-Without removing stop words

# In[34]:


encoding2 = 'utf-8'
bigrams2 = compute_bigrams(corpus2_path,encoding2,False)
for word_pair, count in bigrams2.most_common(20):
    print(f"{word_pair}: {count}")


# ### with k at 50:

# In[35]:


encoding2 = 'utf-8'
bigrams2 = compute_bigrams(corpus2_path,encoding2,False)
for word_pair, count in bigrams2.most_common(50):
    print(f"{word_pair}: {count}")


# ###  BiGrams for Corpus 2 -After removing stop words 

# In[36]:


encoding2 = 'utf-8'
bigrams2 = compute_bigrams(corpus2_path,encoding2,True)
for word_pair, count in bigrams2.most_common(20):
    print(f"{word_pair}: {count}")


# ### with k at 50:

# In[37]:


encoding2 = 'utf-8'
bigrams2 = compute_bigrams(corpus2_path,encoding2,True)
for word_pair, count in bigrams2.most_common(50):
    print(f"{word_pair}: {count}")


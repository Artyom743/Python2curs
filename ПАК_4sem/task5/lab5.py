import nltk
import matplotlib.pyplot as plt
import numpy as np
from nltk.corpus import stopwords, wordnet
from gensim.models import Word2Vec


def top_five(word, model, set_words):
    similar = []
    for word_of_set in set_words:
        if(word_of_set!=word and (word_of_set in model.wv)):
            sim = model.wv.similarity(word, word_of_set)
            similar.append([word_of_set, sim])
    similar = sorted(similar, key= lambda x: x[1], reverse=True)
    print(similar[:5])


word_count = {}
def take_tag(tag):
    if(tag[0] == 'J'):
        return 'a'
    if(tag[0] != 'N' and tag[0] != 'V' and tag[0] != 'J' and tag[0] != 'R'):
        return 'n'
    else:
        return tag[0].lower()

with open('The_Fellowship_Of_The_Ring.txt', 'r', encoding='utf-8') as file:
    text = file.read()

# nltk.download('punkt_tab')
words = []
sentences = text.split('\n')
new_sentences = [sentence for sentence in sentences if(len(sentence)!=0)]
for sentence in new_sentences:
    if sentence[-1] == ' ':
        sentence = sentence[:-1]
    words.append(nltk.word_tokenize(sentence))

# nltk.download('stopwords')
# nltk.download('wordnet')
# nltk.download('averaged_perceptron_tagger_eng')

# print(len(words))

stop_words = set(stopwords.words('english'))

new_words = [[word for word in sentence if word not in stop_words] for sentence in words]


lemmatizer = nltk.stem.WordNetLemmatizer()

final_new_words = [[lemmatizer.lemmatize(word, pos=take_tag(nltk.pos_tag([word])[0][1])) for word in sentence] for sentence in new_words]

set_words = set()

for sentence in final_new_words:
    for word in sentence:
        set_words.add(word)
        if(word_count.get(word) == None):
            word_count[word] = 1
        else:
            word_count[word] = word_count[word]+1

sorted_word_count = dict(sorted(word_count.items(), key = lambda x : x[1], reverse=True))


model_skip_gram = Word2Vec(
    sentences=final_new_words,  
    vector_size=100,              
    window=10,                     
    min_count=5,                    
    sg=1,                             
    epochs=10,                        
    negative=5,                                        
)

model_cbow = Word2Vec(
    sentences=final_new_words,  
    vector_size=100,              
    window=10,                     
    min_count=5,                    
    sg=0,                             
    epochs=10,                        
    negative=5,                                         
)

top_fifth = model_skip_gram.wv.most_similar('ring', topn = 5)
print(top_fifth)
top_five('ring', model_skip_gram, set_words)

context = ['strength', 'ring', 'bearer']

context_vectors = [model_cbow.wv[word] for word in context if word in model_cbow.wv]

context_vector = np.mean(context_vectors, axis=0)

predicted = model_cbow.wv.similar_by_vector(context_vector, topn=5)
for word, similarity in predicted:
    print(f"  {word}: {similarity:.4f}")

groups = []
counts = []

plt.figure(figsize=(10, 6))

for idx, pair in enumerate(sorted_word_count):
    if(idx == 10):
        break
    groups.append(pair)
    counts.append(sorted_word_count[pair])

plt.bar(groups, counts)

plt.show()







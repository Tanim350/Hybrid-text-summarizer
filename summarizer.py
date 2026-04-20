import math
import re

stopwords = [
"the","is","in","and","to","of","a","an","for","on","with","that",
"this","it","as","are","was","were","be","by","or"
]


def sentence_tokenize(text):

    sentences = re.split(r'[.!?]', text)

    sentences = [s.strip() for s in sentences if s.strip()]

    return sentences



def word_tokenize(sentence):

    sentence = re.sub(r'[^a-zA-Z ]','',sentence)

    words = sentence.lower().split()

    words = [w for w in words if w not in stopwords]

    return words



def build_vocabulary(sentences):

    vocab = set()

    for s in sentences:

        words = word_tokenize(s)

        vocab.update(words)

    return list(vocab)



def term_frequency(words, vocab):

    tf = []

    for word in vocab:

        tf.append(words.count(word))

    return tf



def inverse_document_frequency(sentences, vocab):

    idf = []

    total = len(sentences)

    for word in vocab:

        count = 0

        for sentence in sentences:

            if word in word_tokenize(sentence):

                count += 1

        idf.append(math.log((total+1)/(count+1)) + 1)

    return idf



def tfidf_vector(tf, idf):

    return [tf[i]*idf[i] for i in range(len(tf))]



def cosine_similarity(v1, v2):

    dot = sum(v1[i]*v2[i] for i in range(len(v1)))

    mag1 = math.sqrt(sum(x*x for x in v1))

    mag2 = math.sqrt(sum(x*x for x in v2))

    if mag1 == 0 or mag2 == 0:

        return 0

    return dot/(mag1*mag2)
    

def position_score(index, total):

    if index == 0:
        return 1.0   # first sentence

    elif index == total - 1:
        return 0.8   # last sentence

    else:
        return 0.5   # middle


def sentence_tfidf_score(vector):

    if len(vector) == 0:
        return 0

    return sum(vector) / len(vector)
    

def summarize(text, top_n=2):

    sentences = sentence_tokenize(text)
    vocab = build_vocabulary(sentences)
    idf = inverse_document_frequency(sentences, vocab)

    vectors = []

    for sentence in sentences:
        words = word_tokenize(sentence)
        tf = term_frequency(words, vocab)
        vectors.append(tfidf_vector(tf, idf))

    scores = []
    total = len(sentences)

    for i in range(total):

        # Similarity score
        sim_score = 0
        for j in range(total):
            if i != j:
                sim_score += cosine_similarity(vectors[i], vectors[j])

        # TF-IDF score
        tfidf_score = sentence_tfidf_score(vectors[i])

        # Position score
        pos_score = position_score(i, total)

        # Hybrid final score
        final_score = (0.5 * sim_score) + (0.3 * tfidf_score) + (0.2 * pos_score)

        scores.append((final_score, sentences[i]))

    ranked = sorted(scores, reverse=True)

    summary = [ranked[i][1] for i in range(top_n)]

    return summary

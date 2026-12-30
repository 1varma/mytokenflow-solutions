def word_freq(text):
    dict_text = {}
    for word in (text.lower()).split():
        if word not in dict_text:
            dict_text[word] = 1
        else:
            dict_text[word] += 1
    return dict_text

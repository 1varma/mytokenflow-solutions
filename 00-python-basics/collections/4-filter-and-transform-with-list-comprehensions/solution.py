def long_titles(docs, min_words):
    if len(docs) == 0:
        return []
    titles = []
    for doc in docs:
        if len(doc['title'].split()) >= min_words:
            title = doc['title'].upper()
            titles.append(title)
    return titles

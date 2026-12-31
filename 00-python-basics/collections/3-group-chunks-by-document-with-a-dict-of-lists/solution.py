def group_by_doc(chunks):
    seen = set()
    documents = {}
    for chunk in chunks:
        if chunk['doc'] not in seen:
            seen.add(chunk['doc'])
            documents[chunk['doc']]=[chunk['text']]
        else:
            documents[chunk['doc']].append(chunk['text'])
    return documents

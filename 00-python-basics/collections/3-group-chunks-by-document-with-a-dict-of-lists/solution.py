from collections import defaultdict

def group_by_doc(chunks):
    doc = defaultdict(list)
    for chunk in chunks:
        doc[chunk['doc']].append(chunk['text'])

    return doc

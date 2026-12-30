def display_name(slug):
    # TODO
    slug = " ".join(slug.replace("_", "-").split("-"))
    temp = []
    for word in slug.split():
        temp.append(word[0].upper()+word[1:])

    return " ".join(temp)
        

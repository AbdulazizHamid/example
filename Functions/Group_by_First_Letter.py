def group_by_first_letter(words):
    groups = {}
    for word in words:
        if word:
            key = word[0].lower()
            groups.setdefault(key, []).append(word)
    return groups

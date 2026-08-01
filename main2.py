def match_words(words):
    ctr = 0
    l = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            l.append(word)
    print("the matching words are:", l)
    return ctr

count = match_words(['cfc', 'arohi', 'ananta', '1221'])
print("the count of the matching words are:",  count)


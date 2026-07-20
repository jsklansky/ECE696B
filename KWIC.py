
#Break up the input into a list with each sentance in its own area
def read_input(text):
    return text.split("\n")

#For each non-trivial word in each sentance create a new row and append the end
def circularize(titles):
    all_titles = []
    stop_words = ['a', 'the','an','on','it','for','and'] #Basic list of stop words. Can be easily expanded 
    for title in titles:
        temp_title = title
        all_titles.append(title)
        for i in range(1, len(title.split())):
            first_word, rest_of_title = temp_title.split(maxsplit=1)
            temp_title = f"{rest_of_title} {first_word}"
            if first_word not in stop_words:
                all_titles.append(temp_title)
    return all_titles

#Alphebetize the list
def sort_keywords(circular):
    return sorted(circular, key=str.lower)

#Summation of the 3 steps in a single function
def pipe_KWIC(text):
    a = read_input(text)
    b = circularize(a)
    c = sort_keywords(b)
    return c

#test text
text = """This is a test text.
The quick brown fox jumped over the lazy dog.
A third line for redundancy"""

ret = pipe_KWIC(text)   
print(ret)


from textblob import TextBlob

blob = TextBlob("I hate programming. It's so not fun!")
print(blob.sentiment)

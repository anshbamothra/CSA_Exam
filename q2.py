def Reverse_word(sentence):
    return " ".join(sentence.split()[::-1])
sent = "hello world python"
print(Reverse_word(sent))
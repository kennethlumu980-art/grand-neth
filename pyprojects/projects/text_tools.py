# exact vowels form a sentence
import __main__


vowels="a,e,i,o,u"

def main():
    sentence =input("Enter a sentence: ")
    print("Out Put:",shortened(sentence))

def shortened(sentence):
    """return every vowel in the sentence"""
    return "".join( c for c in sentence if c.lower() not in vowels)
def count_vowels(sent):
    # return every vowel in sentence whether upper or lower case
    return sum(1 for c in sent if c.lower() in vowels)
def is_palindrome(text):
    # ignore case ,space and punctuation
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned==cleaned[::-1]

if __name__ ==__main__:
    main()
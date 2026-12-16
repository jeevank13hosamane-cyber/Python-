def analyze_text(text):
    # Your solution here
    
    # 1. Split the text into words and normalize them
    # (make lowercase and remove punctuation)
    words=text.split(" ")
    for i,word in enumerate(words):
        if not words[i].isalpha():
            words[i]=word[:len(word)-1]
    words=[x.lower() for x in words]
    
    # 2. Count the occurrences of each word
    count={}
    for word in words:
        count[word]=count.get(word,0)+1
        
    # 3. Find the number of unique words
    unique_words=0
    for word in count:
        if count[word]>=1:
            unique_words+=1
    # 4. Identify repeated words (appearing more than once)
    repeated_words=[]
    for word in count:
        if count[word]>1:
            repeated_words.append(word)
    # 5. Find palindrome words
    words=set(words)
    words=list(words)
    palindrome=[]
    for word in words:
        if word==word[::-1]:
            palindrome.append(word)
    # 6. Return the results in a dictionary with sorted lists
    return {
        'unique_count':unique_words,
        'repeated_words':sorted(repeated_words),
        'palindromes':sorted(palindrome)
    }
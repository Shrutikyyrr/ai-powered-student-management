from textblob import TextBlob

#sentiment analysis function
def analyze_sentiment( text: str):
    blob = TextBlob(text) # Create a Blob object of textBlob class passed to constructor
    polarity = blob.sentiment.polarity #float value between -1.0 and 1.0
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return{
        "sentiment": sentiment,
        "polarity": polarity
    }

def smart_search(students, query, str):
        query = query.lower()
        results = []
        for student in students:  #students local parameter 
            if query in student.name.lower() or query in student.course.lower():
                results.append(student)
        return results
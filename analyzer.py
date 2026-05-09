from textblob import TextBlob

def analyze_answer(answer):

    # Sentiment Analysis
    sentiment = TextBlob(answer).sentiment.polarity

    confidence_score = max(0, min(100, int((sentiment + 1) * 50)))

    # Keywords
    keywords = [
        "python",
        "project",
        "team",
        "ai",
        "machine learning",
        "experience",
        "development",
        "problem solving"
    ]

    keyword_score = 0

    for word in keywords:
        if word.lower() in answer.lower():
            keyword_score += 10

    keyword_score = min(keyword_score, 100)

    # Answer Length Score
    length_score = min(len(answer.split()) * 2, 100)

    # Final Score
    total_score = (
        confidence_score +
        keyword_score +
        length_score
    ) // 3

    return {
        "confidence_score": confidence_score,
        "keyword_score": keyword_score,
        "length_score": length_score,
        "total_score": total_score
    }
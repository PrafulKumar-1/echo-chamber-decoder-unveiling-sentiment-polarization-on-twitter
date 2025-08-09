import tweepy
from textblob import TextBlob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Twitter API credentials (replace with your own)
consumer_key = "YOUR_CONSUMER_KEY"
consumer_secret = "YOUR_CONSUMER_SECRET"
access_token = "YOUR_ACCESS_TOKEN"
access_token_secret = "YOUR_ACCESS_TOKEN_SECRET"

def authenticate():
    """Authenticates with the Twitter API."""
    auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
    auth.set_access_token(access_token, access_token_secret)
    return tweepy.API(auth)

def fetch_tweets(api, query, num_tweets=100):
    """Fetches tweets based on a query."""
    tweets = []
    try:
        fetched_tweets = api.search_tweets(q=query, count=num_tweets, lang="en")
        for tweet in fetched_tweets:
            tweets.append(tweet.text)
    except tweepy.TweepyException as e:
        print(f"Error fetching tweets: {e}")
    return tweets

def analyze_sentiment(tweets):
    """Analyzes the sentiment of a list of tweets."""
    sentiments = []
    for tweet in tweets:
        analysis = TextBlob(tweet)
        sentiments.append(analysis.sentiment.polarity)
    return sentiments

def cluster_users(sentiments, num_clusters=2):
    """Clusters users based on their sentiment."""
    # In a real application, you'd use a clustering algorithm like KMeans
    # based on user profiles and their tweet sentiments.
    # This is a simplified example that just divides users into two groups
    # based on whether their average sentiment is positive or negative.

    average_sentiment = np.mean(sentiments)
    cluster1 = [s for s in sentiments if s >= average_sentiment]
    cluster2 = [s for s in sentiments if s < average_sentiment]

    return cluster1, cluster2

def track_sentiment_over_time(api, query, days=7, tweets_per_day=20):
    """Tracks sentiment over time."""
    sentiment_data = {}
    for i in range(days):
        date = datetime.now() - timedelta(days=i)
        date_str = date.strftime("%Y-%m-%d")
        tweets = fetch_tweets(api, query, num_tweets=tweets_per_day)
        sentiments = analyze_sentiment(tweets)
        sentiment_data[date_str] = np.mean(sentiments) if sentiments else 0 # Handle empty sentiment list

    return sentiment_data

def plot_sentiment_trend(sentiment_data):
    """Plots the sentiment trend over time."""
    dates = list(sentiment_data.keys())
    sentiments = list(sentiment_data.values())
    plt.figure(figsize=(10, 6))
    plt.plot(dates, sentiments, marker='o')
    plt.xlabel("Date")
    plt.ylabel("Average Sentiment Polarity")
    plt.title("Sentiment Trend Over Time")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    """Main function to execute the analysis."""
    # Synthetic data (in case API keys are not provided)
    synthetic_tweets = [
        "This is a great product!",
        "I hate this service.",
        "The weather is beautiful today.",
        "I'm so disappointed with this.",
        "This is amazing!",
        "Terrible experience.",
        "Love this!",
        "Absolutely awful.",
        "I'm so happy!",
        "This is the worst."
    ]

    # Use synthetic data if API keys are not provided
    if consumer_key == "YOUR_CONSUMER_KEY":
        print("Using synthetic data as Twitter API keys are not configured.")
        sentiments = analyze_sentiment(synthetic_tweets)
        cluster1, cluster2 = cluster_users(sentiments)
        print(f"Cluster 1 (Positive): {cluster1}")
        print(f"Cluster 2 (Negative): {cluster2}")

        # Simulate sentiment over time with synthetic data
        synthetic_sentiment_data = {
            (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d"): np.random.uniform(-0.5, 0.5) for i in range(7)
        }
        plot_sentiment_trend(synthetic_sentiment_data)

    else:
        api = authenticate()
        query = "controversial topic"  # Replace with your topic
        sentiment_data = track_sentiment_over_time(api, query)
        plot_sentiment_trend(sentiment_data)

        tweets = fetch_tweets(api, query)
        sentiments = analyze_sentiment(tweets)
        cluster1, cluster2 = cluster_users(sentiments)
        print(f"Cluster 1 (Positive): {cluster1}")
        print(f"Cluster 2 (Negative): {cluster2}")

if __name__ == "__main__":
    main()
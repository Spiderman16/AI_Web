# Import necessary modules from Flask
from flask import Flask, render_template, request

# Create a new Flask application
app = Flask(__name__)

# Define a main route ("/") that returns a simple message
@app.route("/")
def home():
    """
    Main route to check if the Flask app is up and running.
    """
    return "Flask app is up and running!"

# Function for sentiment analysis using TextBlob
def analyze_sentiment(text):
    """
    Analyzes the sentiment of the input text using TextBlob.
    
    Parameters:
    - text (str): Input text for sentiment analysis.
    
    Returns:
    - str: Sentiment classification (Positive, Negative, or Neutral).
    """
    # Create a TextBlob object
    blob = TextBlob(text)
    
    # Get the sentiment polarity (-1 to 1)
    sentiment_polarity = blob.sentiment.polarity
    
    # Classify sentiment based on polarity
    if sentiment_polarity > 0:
        return "Positive"
    elif sentiment_polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Define a new route for sentiment analysis form
@app.route("/analyze", methods=["GET", "POST"])
def analyze_form():
    """
    Route to display a sentiment analysis form and process form submissions.
    """
    if request.method == "POST":
        # Get text input from the form
        text_input = request.form["text_input"]
        
        # Call the sentiment analysis function
        sentiment_result = analyze_sentiment(text_input)
        
        # Render the results template with sentiment analysis result
        return render_template("results.html", text_input=text_input, sentiment_result=sentiment_result)
    
    # Render the form template for GET requests
    return render_template("form.html")

# Run the Flask application
if __name__ == "__main__":
    app.run(debug=True)

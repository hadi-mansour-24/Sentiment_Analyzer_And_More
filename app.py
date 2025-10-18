# Import necessary modules from Flask and our custom Python modules
from flask import Flask, render_template, request
from modules.summarize import summarize_text  # Function to summarize text
from modules.sentiment import analyze_sentiment  # Function to analyze sentiment
from modules.spell_checker import spell_check  # Function to correct spelling
from modules.ner import get_entities  # Function to extract named entities

# Create the Flask app
app = Flask(__name__)


# Define a route for the homepage ("/") that supports both GET and POST methods
@app.route("/", methods=["GET", "POST"])
def index():
    output = ""  # Variable to hold the result
    user_input = ""  # Variable to hold the input text
    selected_option = ""  # Variable to track selected tool (summarize, sentiment, etc.)

    # If the form is submitted (POST request)
    if request.method == "POST":
        user_input = request.form["user_input"]  # Get the input text from the form
        selected_option = request.form["service"]  # Get which tool the user selected

        # Depending on the selected tool, call the appropriate function from modules imported
        if selected_option == "Summarize":
            output = summarize_text(user_input)
        elif selected_option == "Sentiment Analysis":
            output = analyze_sentiment(user_input)
        elif selected_option == "Spell Checker":
            output = spell_check(user_input)
        elif selected_option == "Name Entity Recognition":
            output = get_entities(user_input)

    # Render the HTML template and send back the values to display on the web page
    return render_template(
        "index.html",  # The template file
        output=output,  # Result of text processing to display
        user_input=user_input,  # Send user input in the form to index.html
        selected_option=selected_option,  # Send selected option to index.html
    )


# Run the app in debug mode (helps during development to display errors)
if __name__ == "__main__":
    app.run(debug=True)

# Import the language tool library for grammar and spelling correction
import language_tool_python


# This function takes a text input and returns the corrected version
def spell_check(text):
    # Create a language tool object for US English
    tool = language_tool_python.LanguageTool("en-US")

    # Check the text for grammar, spelling, and style issues
    corrected = tool.check(text)

    # Apply the corrections and return the fixed version of the text to display
    return language_tool_python.utils.correct(text, corrected)

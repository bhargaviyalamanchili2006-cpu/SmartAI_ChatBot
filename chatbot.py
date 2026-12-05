def get_response(user):

    if "hello" in user or "hi" in user:
        return "Hello! Welcome to SmartAI!"

    elif "your name" in user:
        return "I am SmartAI, your personal assistant."

    elif "python" in user:
        return "Python is a popular programming language."

    elif "aiml" in user:
        return "AIML stands for Artificial Intelligence and Machine Learning."

    elif "study" in user:
        return "Keep learning! Practice makes you better."

    elif "machine learning" in user:
        return "Machine Learning allows computers to learn from data."

    elif "data science" in user:
        return "Data Science uses data to find useful information."

    elif "who created you" in user:
        return "I was created as a Python project."

    elif "thank you" in user:
        return "You're welcome! Happy to help."

    elif "bye" in user:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't know that yet."

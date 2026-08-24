from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# FAQ Questions
questions = [
    "What is Python?",
    "How can I reset my password?",
    "How do I create an account?",
    "How can I contact customer support?",
    "What payment methods are available?",
    "How can I cancel my order?"
]

# FAQ Answers
answers = [
    "Python is a popular programming language used for web development, AI, and data science.",
    "You can reset your password by clicking the 'Forgot Password' option on the login page.",
    "You can create an account by clicking the Sign Up button and entering your details.",
    "You can contact customer support through email or phone.",
    "We accept credit cards, debit cards, UPI and net banking.",
    "You can cancel your order from the Orders section before it is shipped."
]

# Convert questions into numerical form
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

# Chatbot function
def chatbot(user_question):
    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(user_vector, question_vectors)

    best_match = similarity.argmax()
    score = similarity[0][best_match]

    if score < 0.2:
        return "Sorry, I don't understand your question."

    return answers[best_match]


# Start chatbot
print("===== FAQ CHATBOT =====")
print("Type 'exit' to stop the chatbot.")

while True:
    user_question = input("\nYou: ")

    if user_question.lower() == "exit":
        print("Bot: Thank you! Goodbye.")
        break

    response = chatbot(user_question)
    print("Bot:", response)
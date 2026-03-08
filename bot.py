# bot.py
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Create a chatbot instance
chatbot = ChatBot(
    'SimpleBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',  # stores responses
    database_uri='sqlite:///db.sqlite3',  # local database
    logic_adapters=[
        'chatterbot.logic.BestMatch',         # best response match
        'chatterbot.logic.MathematicalEvaluation'  # math queries
    ]
)

# Train the chatbot with English corpus
trainer = ChatterBotCorpusTrainer(chatbot)
trainer.train('chatterbot.corpus.english')

# Function to get response
def get_response(user_input):
    response = chatbot.get_response(user_input)
    return response
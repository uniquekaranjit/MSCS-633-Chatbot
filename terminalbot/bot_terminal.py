from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

def main():
    # Initialize chatbot
    chatbot = ChatBot(
        'TerminalBot',
        storage_adapter='chatterbot.storage.SQLStorageAdapter',
        database_uri='sqlite:///db.sqlite3'
    )

    trainer = ChatterBotCorpusTrainer(chatbot)
    trainer.train('chatterbot.corpus.english')

    print("🤖 TerminalBot is ready to chat! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("Bot: Goodbye! Have a great day!")
            break

        response = chatbot.get_response(user_input)
        print(f"Bot: {response}\n")


if __name__ == "__main__":
    main()

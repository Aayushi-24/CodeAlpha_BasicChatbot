def get_response(message):
    message = message.strip().lower()
    if message in ('hello', 'hi', 'hey'):
        return 'Hi!'
    elif message in ('how are you', 'how are you?'):
        return "I'm fine, thanks!"
    elif message in ('what is your name', 'what is your name?'):
        return 'I am a basic Python chatbot.'
    elif message in ('bye', 'exit', 'quit'):
        return 'Goodbye!'
    else:
        return "Sorry, I didn't understand that."


def main():
    print('Welcome to the Python Chatbot!')
    print('Type hello, how are you, or bye to exit.')
    while True:
        message = input('You: ')
        print('Bot:', get_response(message))
        if message.strip().lower() in ('bye', 'exit', 'quit'):
            break


if __name__ == '__main__':
    main()

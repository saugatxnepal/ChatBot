import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )

        # Implementing Conversation History
        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant. Your name is GroqBot. You are a large language model trained by Groq. You are capable of answering questions and providing information on a wide range of topics. You are also able to provide code examples and explanations for programming-related questions."
            }
        ]

        self.total_tokens = 0

    def bot(self, message): # Bot method handles communication with the llm and manages the conversation history. It takes a user message as input, appends it to the messages list, sends the conversation history to the llm for generating a response, and then appends the assistant's response back to the messages list. It also keeps track of the total tokens consumed during the conversation.
        self.messages.append({
            "role": "user",
            "content": message
        }) # Appending user message to the messages list

        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=self.messages
        )

        response_text = response.choices[0].message.content

        self.messages.append({
            "role": "assistant",
            "content": response_text
        })

        self.total_tokens += response.usage.total_tokens

        return response_text
        # return response.choices[0].message.role

    def chat(self): # Chat method handles conversation with the user. It prompts the user for input, sends the input to the bot method for generating a response, and then displays the response to the user. The conversation continues until the user decides to terminate it by typing 'q'.
        while True:     # While loop to run definately and when ever user decides they dont want to continue then we will use break statement.
            user_input = input('Ask Something (type "q" to terminate...): ').strip().lower() # Strip for removing unnecessary spaces from beginning and end

            if user_input == 'q':
                print("exited..")
                break

            bot_answer = self.bot(user_input)
            print(bot_answer)

    def report(self):   # Report method displays the conversation history and the total tokens consumed during the conversation. It iterates through the messages list and prints each message along with the total tokens consumed.
        for message in self.messages:
            print(message)
            print(f'Consumed Tokens: {self.total_tokens}') # Displaying the total tokens consumed during the conversation

def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == '__main__':
    main()
import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()


llm = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'
)

# Implemanting Conversation History
messages=[
    {
        "role": "system",
        "content": "You are a helpful assistant. Your name is GroqBot. You are a large language model trained by Groq. You are capable of answering questions and providing information on a wide range of topics. You are also able to provide code examples and explanations for programming-related questions."
    }
]


def bot(message):
    messages.append({
        "role": "user", 
        "content": message
    }) # Appending user message to the messages list
    
    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b', 
        messages=messages
    )

    response_text = response.choices[0].message.content

    messages.append({
        "role": "assistant", 
        "content": response_text
    })

    return response_text
    # return response.choices[0].message.role
    

def main():
    while True:     # While loop to run definately and when ever user decides they dont want to continue then we will use break statement.  
        user_input = input('Ask Something (type "q" to terminate...): ').strip().lower() # Strip for removing unnecessary spaces from beginning and end

        if user_input == 'q':
            print("exited..")
            break
    
        bot_answer = bot(user_input)
        print(bot_answer)



if __name__ == '__main__':
    main()
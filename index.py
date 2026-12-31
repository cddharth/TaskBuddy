import os
from dotenv import load_dotenv
from openai import OpenAI
import sys
from system_prompt import SYSTEM_PROMPT

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

try:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
except Exception as e:
    print(f"Error creating OpenAI client: {e}")
    sys.exit(1)



def main():
    messages = [
        {
            "role" : "system",
            "content" : SYSTEM_PROMPT
        }
    ]


    print("-"*50)
    print("TaskBuddy : Hey there, What's on your mind?")
    print("Dump your task here and I will organize them:")
    print("-"*50)


    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
                print("\nTaskBuddy: Goodbye!")
                break

            if not user_input:
                continue


            messages.append({
                "role" : "user",
                "content" : user_input
            })

            response = client.chat.completions.create(
                model="nvidia/nemotron-3.5-super-vl:free",
                messages = messages
            )

            reply = response.choices[0].message.content
            print(f"\nTaskBuddy : {reply}")

            messages.append({
                "role" : "assistant",
                "content" : reply
            })

        except KeyboardInterrupt:
            print("\nTaskBuddy: Goodbye!")
            break
        except Exception as e:
            print(f"\nAn error occured: {e}")
            break
        
if __name__ == "__main__":
    main()
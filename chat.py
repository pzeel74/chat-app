import os
import sys
from openai import OpenAI, AuthenticationError, RateLimitError, APIError
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("Error: OPENAI_API_KEY not found in environment variables.")
    print("Please create a .env file with your API key.")
    sys.exit(1)

try:
    client = OpenAI(api_key=api_key)
except Exception as e:
    print(f"Error initializing OpenAI client: {e}")
    sys.exit(1)


def chat():
    """
    Start a conversation with OpenAI's ChatGPT.
    Maintains conversation history for context-aware responses.
    """
    print("\n" + "="*50)
    print("OpenAI Chat Application")
    print("="*50)
    print("Start chatting with AI! (type 'quit' to exit)")
    print("="*50 + "\n")

    # Initialize conversation history
    conversation_history = []

    while True:
        # Read user input
        user_input = input("You: ").strip()

        if user_input.lower() == 'quit':
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        try:
            # Append user message to conversation history
            conversation_history.append({"role": "user", "content": user_input})

            # Send to OpenAI API with full conversation history
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=conversation_history
            )

            # Get assistant's response
            assistant_message = response.choices[0].message.content

            # Append assistant's response to conversation history
            conversation_history.append({"role": "assistant", "content": assistant_message})

            # Print response
            print(f"\nAssistant: {assistant_message}\n")

        except AuthenticationError:
            print("\nError: Invalid API key. Please check your OPENAI_API_KEY.")
            break
        except RateLimitError:
            print("\nError: Rate limit exceeded. Please wait and try again.")
        except APIError as e:
            print(f"\nError: OpenAI API error - {e}")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    chat()

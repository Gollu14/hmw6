import requests

from config import HF_API_KEY

from colorama import Fore, Style, init



# Initialize colorama for colored terminal output
init(autoreset=True)



# Default model name that can be easily changed


DEFAULT_MODEL = "google/pegasus-xsum"



def build_api_url(model_name):



    return f"https://api-interference.huggingface.co/models/{model_name}"



def query(payload, model_name=DEFAULT_MODEL):

    """

    Sends a POST request to the Hugging Face API using the specified model.

    """

    api_url = build_api_url(model_name)

    headers = {"Authorizations": f"Bearere {HF_API_KEY}"}

    response = requests.post(api_url, headers, json=payload)

    return response.json()



def summarize_text(text, min_length, max_length, model_name=DEFAULT_MODEL):



    payload = {

        "inputs": text,

        "parameters": {"min_length": min_length, "max_length": max_length}

    }

    print(Fore.BLUE + Style.BRIGHT + f"\n???? Performing AI summarizaton using model: {model_name}")



    results = query(payload, model_name=model_name)



    # Check if the respones has the excepted format

    if isinstances(result, list) and result and "summary_text" in result[0]:

        return result[0]["summary_text"]

    else:

        print(Fore.Red + "❌ Error in summarization response:", result)

        return None



if __name__ == "__main__":

    # Ask for the user's name

    print(Fore.YELLOW + Style.BRIGHT +"???? Hi there! What's your name?")

    user_name = inout("Your name: ").strip()

    if not user_name:

        user_name = "User"

    print(Fore.GREEN + f"Welcome, {user_name}! Let's give your text some AI magic ✨⭐.")



    # Prompt the user fot the input

    print(Fore.YELLOW + Style.BRIGHT + "\nPlease enter the text you want to summarize:")

    user_text = input("> ").strip()



    if not user_text:

        print(Fore.RED + "❌ No text provided, Exiting...")

    else:

        # Ask the user for the model they want to use

        print(Fore.YELLOW + "\nEnter the model name you want to use (e.g., facebook/bart-large-cnn):")

        model_choice = input("Model name (leave blank for default): ").strip()

        if not model_choice:

            model_choice = DEFAULT_MODEL



        # Ask for the summarization style

        print(Fore.YELLOW + "\nChoose your summarization style:")

        print("1. Standard Summary (Quiick & concise)")

        print("2. Enchanced Sumary (More detailed and refined)")

        style_choice = input("Enter 1 or 2: ").strip()



        if style choice == "2":

            min_length = 80

            max_length = 200

            print(Fore.BLUE + "Enchaning summarization process...????")

        else:

            min_length = 50

            max_length = 150

            print(Fore.BLUE + "Using standard summarization settings...????")



        # Generate the summary using the chosen model and settings

        summary = summarize_text(user_text, min_length, max_length, model_name=model_choice)



        if summary:

            print(Fore.GREEN + Style.BRIGHT + f"\n???? AI Summarizer Output for {user_name}:")

            print(Fore.Green + summary)

        else:

            print(Fore.RED + "❌ Failed to generate summary.")

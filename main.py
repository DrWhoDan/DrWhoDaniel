import threading
import sys
from llm_services.inflection_pi import get_inflection_response
from llm_services.google_gemini import get_gemini_response
from llm_services.chatgpt import get_chatgpt_response

def worker(target_func, prompt, results, key):
    """A simple worker function to execute the target function and store the result."""
    results[key] = target_func(prompt)

def main():
    """
    The main function to run the application.
    """
    if len(sys.argv) < 2:
        print("Usage: python main.py <prompt>")
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])

    results = {}
    threads = []

    # Create and start threads for each LLM service
    threads.append(threading.Thread(target=worker, args=(get_inflection_response, prompt, results, "inflection")))
    threads.append(threading.Thread(target=worker, args=(get_gemini_response, prompt, results, "gemini")))
    threads.append(threading.Thread(target=worker, args=(get_chatgpt_response, prompt, results, "chatgpt")))

    for thread in threads:
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()

    # Print the results
    print("\n--- Inflection PI Response ---")
    print(results.get("inflection", "No response"))

    print("\n--- Google Gemini Response ---")
    print(results.get("gemini", "No response"))

    print("\n--- ChatGPT Response ---")
    print(results.get("chatgpt", "No response"))

if __name__ == "__main__":
    main()

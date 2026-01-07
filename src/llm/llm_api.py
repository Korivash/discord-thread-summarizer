import openai

class LLM:
    def __init__(self, api_key):
        openai.api_key = api_key

    def summarize_text(self, text):
        try:
            response = openai.Completion.create(
                engine="text-davinci-003",
                prompt=f"Summarize the following text: {text}",
                max_tokens=150,
                n=1,
                stop=None,
                temperature=0.7,
            )
            summary = response.choices[0].text.strip()
            return summary
        except Exception as e:
            print(f"Error during summarization: {e}")
            return "Failed to generate summary."

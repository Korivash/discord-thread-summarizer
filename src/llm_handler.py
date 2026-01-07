import openai

class LLMHandler:
    def __init__(self, config):
        openai.api_key = config.openai_api_key

    def summarize_text(self, text):
        """
        Summarizes the given text using OpenAI's GPT API.
        """
        try:
            response = openai.Completion.create(
                engine="text-davinci-003",  # Or any other suitable engine
                prompt=f"Summarize the following text:\n{text}",
                max_tokens=150,
                n=1,
                stop=None,
                temperature=0.5,
            )
            summary = response.choices[0].text.strip()
            return summary
        except Exception as e:
            print(f"Error during summarization: {e}")
            return None

class Intent_detector:

    def __init__(self):
        self.intent_keywords = {
            "comparison": [
                "compare",
                "comparison",
                "vs",
                "versus",
                "difference"
            ],
            "recommendation": [
                "recommend",
                "suggest",
                "best",
                "buy",
                "choose"
            ],
            "summarization": [
                "summarize",
                "summary",
                "brief",
                "short"
            ],
            "explanation": [
                "explain",
                "what",
                "why",
                "how"
            ]
        }

    def detect(self, text: str):

        print(text)

        text = text.lower()

        for intent, keywords in self.intent_keywords.items():

            for keyword in keywords:

                if keyword in text:

                    remaining_text = text.replace(keyword, "").strip()

                    return intent, remaining_text

        return "unknown", text
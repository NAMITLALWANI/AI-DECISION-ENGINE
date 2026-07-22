class Entity_extrator:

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

    def extract(self, text: str):

        text = text.lower()

        if " and " in text:

            parts = text.split(" and ")

            left = parts[0]
            right = parts[1]

            for intent, keywords in self.intent_keywords.items():

                for keyword in keywords:

                    if keyword in text:

                        left = left.replace(keyword, "").strip()
                        right = right.replace(keyword, "").strip()

                        entities = [left, right]

                        remaining_text = text

                        for entity in entities:
                            remaining_text = remaining_text.replace(entity, "")

                        remaining_text = remaining_text.strip()

                        return entities, remaining_text

        return [], text
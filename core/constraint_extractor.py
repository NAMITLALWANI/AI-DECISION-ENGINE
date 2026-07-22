import re


class Constraint_extractor:

    def extract(self, text: str):

        constraints = {}

        budget = re.search(r"under\s+(\d+)", text.lower())

        if budget:
            constraints["budget"] = int(budget.group(1))
            text = text.replace(budget.group(0), "").strip()

        return constraints, text
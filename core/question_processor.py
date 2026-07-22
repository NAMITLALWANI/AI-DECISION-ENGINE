from core.modules import Question
from core.intent_detector import Intent_detector
from core.entity_extractor import Entity_extrator
from core.constraint_extractor import Constraint_extractor


class Question_processor:

    def __init__(self):
        self.intent_detector = Intent_detector()
        self.entity_extrator = Entity_extrator()
        self.constraint_extractor = Constraint_extractor()

    def process(self, text: str) -> Question:

        intent, remaining_text = self.intent_detector.detect(text)

        entities, remaining_text = self.entity_extrator.extract(remaining_text)

        constraints, remaining_text = self.constraint_extractor.extract(remaining_text)

        return Question(
            raw_text=text,
            intent=intent,
            entities=entities,
            constraints=constraints
        )
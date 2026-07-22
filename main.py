from core.question_processor import Question_processor

processor = Question_processor()

question = processor.process(
    "Compare MacBook Air M4 and ASUS Zephyrus G16 under 100000"
)

print(question)
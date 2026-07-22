from core.question_processor import Question_processor
processor = Question_processor()

test_questions = [
    "Compare MacBook Air and ASUS Zephyrus",
    "Compare iPhone and Samsung",
    "Recommend a gaming laptop",
    "Explain transformers",
    "Summarize this article",
    "Best laptop under 1 lakh",
    "Should I buy a MacBook?",
    "Compare Python and Java",
    "Compare MacBook Air and ASUS Zephyrus",
    "Compare iPhone and Samsung"
]

for question in test_questions:
    print("=" * 50)
    print(question)
    print(processor.process(question))
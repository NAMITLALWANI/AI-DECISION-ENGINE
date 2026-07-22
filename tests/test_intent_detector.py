from core.intent_detector import Intent_detector

detector = Intent_detector()

intent, remaining_text = detector.detect(
    "Compare MacBook Air M4 and ASUS Zephyrus G16 under 100000"
)

print("Intent:", intent)
print("Remaining Text:", remaining_text)
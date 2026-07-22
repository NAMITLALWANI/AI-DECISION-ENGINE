from core.constraint_extractor import Constraint_extractor

extractor = Constraint_extractor()

constraints, remaining = extractor.extract(
    "under 100000"
)

print("Constraints:", constraints)
print("Remaining:", remaining)
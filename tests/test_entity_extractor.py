from core.entity_extractor import Entity_extrator

extractor = Entity_extrator()

entities, remaining = extractor.extract(
    "Compare MacBook Air M4 and ASUS Zephyrus G16 under 100000"
)

print("Entities:", entities)
print("Remaining:", remaining)
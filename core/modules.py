from dataclasses import dataclass, field 

@dataclass
class Question:
    raw_text: str
    intent :str ='unknown'
    entities: list[str] = field(default_factory=list)
    constraints:dict= field(default_factory=dict)

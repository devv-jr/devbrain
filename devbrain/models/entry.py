from dataclasses import dataclass
from typing import Optional
import json

@dataclass
class Entry:
    id: Optional[int] # id del entry, puede ser None si aun no se guardó
    type: str # idea, bug o task
    text: str # contenido del entry
    tags: list[str] # lista de strings
    created_at: str # ISO Datetime
    completed: bool # False por defecto
    
    @classmethod
    def from_row(cls, row):
        return cls(
            id=row['id'],
            type=row['type'],
            text=row['text'],
            tags=json.loads(row['tags']),
            created_at=row['created_at'],
            completed=bool(row['completed'])
        )
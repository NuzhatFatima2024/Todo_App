from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with ID, title, description, status, and creation_time.
    """
    id: int
    title: str
    description: Optional[str]
    status: bool  # True for complete, False for incomplete
    creation_time: datetime

    def __post_init__(self):
        """Validate the task attributes after initialization."""
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")
        
        if not isinstance(self.title, str) or len(self.title) < 1 or len(self.title) > 1000:
            raise ValueError("Title must be a string between 1 and 1000 characters")
        
        if self.description is not None:
            if not isinstance(self.description, str) or len(self.description) > 1000:
                raise ValueError("Description must be a string of 1000 characters or less")
        
        if not isinstance(self.status, bool):
            raise ValueError("Status must be a boolean value")
        
        if not isinstance(self.creation_time, datetime):
            raise ValueError("Creation time must be a datetime object")
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any


@dataclass
class TodoItem:
    """
    Represents a single todo item with properties including ID, description text, and completion status.
    """
    id: int
    description: str
    completed: bool
    created_at: str

    def __post_init__(self):
        """Validate the TodoItem after initialization."""
        if self.id <= 0:
            raise ValueError("ID must be a positive integer")
        if not self.description or not self.description.strip():
            raise ValueError("Description cannot be empty")
        if len(self.description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")
        if not isinstance(self.completed, bool):
            raise ValueError("Completed must be a boolean value")
        # Validate ISO 8601 timestamp format
        try:
            datetime.fromisoformat(self.created_at.replace("Z", "+00:00"))
        except ValueError:
            raise ValueError("Created_at must be a valid ISO 8601 timestamp")

    def to_dict(self) -> Dict[str, Any]:
        """Convert the TodoItem to a dictionary representation."""
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TodoItem':
        """Create a TodoItem from a dictionary representation."""
        return cls(
            id=data["id"],
            description=data["description"],
            completed=data["completed"],
            created_at=data["created_at"]
        )
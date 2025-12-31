# Data Model: Todo CLI App

## Task Entity

### Attributes
- **id**: Integer (auto-incrementing, unique)
  - Generated automatically when task is created
  - Starts from 1 and increments with each new task
- **title**: String (required, max 1000 characters)
  - Provided by user when creating task
  - Cannot be empty
- **description**: String (optional, max 1000 characters)
  - Provided by user when creating or updating task
  - Can be empty or null
- **status**: Boolean
  - True if task is complete, False if incomplete
  - Defaults to False (incomplete) when task is created
- **created_at**: DateTime
  - Timestamp when task was created
  - Used for ordering tasks by creation time

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- Title must be provided and not empty (1-1000 characters)
- Description can be empty but limited to 1000 characters if provided
- ID must be unique within the system
- Status must be a boolean value

### State Transitions
- Initial state: status = False (incomplete)
- State change: status can be toggled between True (complete) and False (incomplete)
- No other state transitions

### Lifecycle
- Creation: When user adds a new task
- Update: When user modifies title, description, or toggles status
- Deletion: When user deletes a task
- No persistence beyond application runtime
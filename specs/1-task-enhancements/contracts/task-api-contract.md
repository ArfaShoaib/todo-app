# API Contracts: Task Enhancements

## Task Model Extension

### New Task Fields
- `priority`: string (enum: "High", "Medium", "Low", default: "Medium")
- `tags`: array of strings (default: [])

### Updated Task Creation
```
POST /tasks
{
  "description": "string (required)",
  "priority": "string (optional, default: 'Medium')",
  "tags": "array of strings (optional, default: [])"
}
```

Response:
```
{
  "id": "integer",
  "description": "string",
  "completed": "boolean",
  "priority": "string",
  "tags": "array of strings"
}
```

### Updated Task Update
```
PUT /tasks/{id}
{
  "description": "string (optional)",
  "priority": "string (optional)",
  "tags": "array of strings (optional)"
}
```

## New Functional Endpoints

### Search Tasks
```
GET /tasks/search?q={keyword}
```
Response: Array of Task objects matching the keyword in description

### Filter Tasks
```
GET /tasks?status={completed|pending}&priority={High|Medium|Low}&tag={tag_name}
```
Response: Array of Task objects matching all filter criteria

### Sort Tasks
```
GET /tasks?sort={priority|alphabetical|status}&order={asc|desc}
```
Response: Array of Task objects sorted according to criteria
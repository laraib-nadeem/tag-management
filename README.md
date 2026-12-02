# Tag Management Microservice

A REST API that adds and removes tags associated with items.

## Setup

```bash
uv venv --python 3.12 --managed-python
source .venv/bin/activate
uv pip install -r requirements.txt
python app.py
```

The service runs at http://127.0.0.1:5002.

## Communication Contract

The microservice communicates through HTTP POST requests
using JSON. The requesting program is responsible for
storing the returned tags.

### Add a Tag

Endpoint: POST /tags/add

Example request:

```json
{
  "id": "1",
  "tags": ["school"],
  "tag": "urgent"
}
```

Example response (HTTP 200):

```json
{
  "id": "1",
  "tags": ["school", "urgent"]
}
```

If the tag already exists, the list remains unchanged.

### Remove a Tag

Endpoint: POST /tags/remove

Example request:

```json
{
  "id": "1",
  "tags": ["school", "urgent"],
  "tag": "urgent"
}
```

Example response (HTTP 200):

```json
{
  "id": "1",
  "tags": ["school"]
}
```

If the tag does not exist, the list remains unchanged.

## Error Handling

Invalid requests return HTTP 400.

```json
{
  "error": "Invalid request"
}
```

## Implementation Details

- Tag matching is case-sensitive.
- Duplicate tags are not added.
- Leading and trailing whitespace is removed from new tags.
- The service does not maintain its own persistent storage.
- CORS permits requests from local development port 8000.
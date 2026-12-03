# Tag Management Microservice

## Communication Contract

### Microservice

Tag Management

### How to Request Data

The microservice accepts HTTP POST requests at:

`http://127.0.0.1:5002/tags/add`

`http://127.0.0.1:5002/tags/remove`

Send a JSON object containing:

- `id`: The item's unique identifier (string).
- `tags`: A list of existing tags (strings).
- `tag`: The tag to add or remove (string).

Example request to add a tag:

```python
import requests

payload = {
    "id": "a1",
    "tags": ["school"],
    "tag": "urgent"
}

response = requests.post(
    "http://127.0.0.1:5002/tags/add",
    json=payload,
    timeout=10
)
```

Example request to remove a tag:

```python
import requests

payload = {
    "id": "a1",
    "tags": ["school", "urgent"],
    "tag": "urgent"
}

response = requests.post(
    "http://127.0.0.1:5002/tags/remove",
    json=payload,
    timeout=10
)
```

### How to Receive Data

The microservice returns JSON containing:

- `id`: The original item's identifier.
- `tags`: The updated list of tags.

Example successful response after adding a tag:

```json
{
    "id": "a1",
    "tags": ["school", "urgent"]
}
```

Example successful response after removing a tag:

```json
{
    "id": "a1",
    "tags": ["school"]
}
```

Example code to receive the response:

```python
if response.status_code == 200:
    data = response.json()
    print(data["id"])
    print(data["tags"])
else:
    print("Request failed:", response.status_code)
```

Invalid request data returns HTTP 400 with an error message.

Tag matching is case-sensitive. Adding an existing tag
or removing a nonexistent tag leaves the list unchanged.

The requesting program is responsible for storing the
updated tags.

### Performance Requirement

After one warm-up request on localhost, at least 95
of 100 sequential add-tag requests with 100 existing
short tags must return within 100 milliseconds each,
measured by the client.

Performance test results:

- Requests within 100 ms: 100/100
- Average response time: 0.88 ms
- Fastest response time: 0.70 ms
- Slowest response time: 1.41 ms
- Result: PASS

### Reliability Requirement

Across 20 consecutive requests using identical item
data and the same tag to remove, the service must
return the same tag list in the same order every time.

Reliability test results:

- Successful requests: 20/20
- Reliability: 100%
- Result: PASS

### Reproducing Test Results

Start the microservice and execute the following
commands in a separate terminal:

```bash
python test_performance.py
python test_reliability.py
```

## UML Sequence Diagram

```mermaid
sequenceDiagram
    participant A as Main Program
    participant B as Tag Management Microservice

    alt Add Tag
        A->>B: POST /tags/add (id, tags, tag)
        B->>B: Validate request
        B->>B: Check whether tag exists
        B->>B: Add tag if unique
        B-->>A: JSON (id, updated tags)
    else Remove Tag
        A->>B: POST /tags/remove (id, tags, tag)
        B->>B: Validate request
        B->>B: Remove matching tag
        B-->>A: JSON (id, updated tags)
    end
```

## Setup

```bash
uv venv --python 3.12 --managed-python
source .venv/bin/activate
uv pip install -r requirements.txt
python app.py
```
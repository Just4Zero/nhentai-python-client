# nhentai-client

A nhentai client generated with datamodel-code-generator

## Rate limits and authentication

Rate limits and authentication are documented in the official API docs: https://nhentai.net/api/v2/docs

Send a descriptive `User-Agent` with your application name, version, and a contact or project URL.

## Sync usage

```python
from nhentai_client import Client

with Client(
    api_key="Key YOUR_API_KEY",
    default_headers={
        "User-Agent": "AppName/version (contact or project URL)",
    },
) as client:
    print(client.default.api_root_api_v2_get())
```

## Async usage

```python
import asyncio

from nhentai_client import AsyncClient

async with AsyncClient(
    api_key="Key YOUR_API_KEY",
    default_headers={
        "User-Agent": "AppName/version (contact or project URL)",
    },
) as client:
    print(await client.default.api_root_api_v2_get())
```

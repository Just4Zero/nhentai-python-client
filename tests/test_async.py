from typing import Final
from unittest import IsolatedAsyncioTestCase

from nhentai_client import AsyncClient
from nhentai_client.errors import APIConnectionError, ConfigurationError
from nhentai_client.options import RequestOptions

UNREACHABLE_SERVER: Final = "http://127.0.0.1:1"


class AsyncClientTestCase(IsolatedAsyncioTestCase):
    async def test_get_version(self) -> None:
        async with AsyncClient() as client:
            response = await client.default.api_root_api_v2_get()
            self.assertTrue(response.version)

    async def test_unreachable(self) -> None:
        async with AsyncClient(base_url=UNREACHABLE_SERVER) as client:
            with self.assertRaises(APIConnectionError):
                await client.default.api_root_api_v2_get(options=RequestOptions(max_retries=0))

    async def test_missing_credentials(self) -> None:
        async with AsyncClient(base_url=UNREACHABLE_SERVER) as client:
            with self.assertRaises(ConfigurationError) as ctx:
                await client.galleries.get_popular_galleries_api_v2_galleries_popular_get()
        self.assertEqual(ctx.exception.reason, "missing_credentials")

from typing import Final
from unittest import TestCase

from nhentai_client import Client
from nhentai_client.errors import APIConnectionError, ConfigurationError
from nhentai_client.options import RequestOptions

UNREACHABLE_SERVER: Final = "http://127.0.0.1:1"


class ClientTestCase(TestCase):
    def test_get_version(self) -> None:
        with Client() as client:
            response = client.default.api_root_api_v2_get()
            self.assertTrue(response.version)

    def test_unreachable(self) -> None:
        with Client(base_url=UNREACHABLE_SERVER) as client, self.assertRaises(APIConnectionError):
            client.default.api_root_api_v2_get(options=RequestOptions(max_retries=0))

    def test_missing_credentials(self) -> None:
        with Client(base_url=UNREACHABLE_SERVER) as client, self.assertRaises(ConfigurationError) as ctx:
            client.galleries.get_popular_galleries_api_v2_galleries_popular_get()
        self.assertEqual(ctx.exception.reason, "missing_credentials")

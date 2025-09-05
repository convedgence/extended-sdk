from typing import Dict, Optional
from urllib.parse import urlparse

import aiohttp
from aiohttp import BasicAuth

from x10.errors import X10Error
from x10.perpetual.accounts import StarkPerpetualAccount
from x10.perpetual.configuration import EndpointConfig
from x10.utils.http import CLIENT_TIMEOUT, get_url


class BaseModule:
    __endpoint_config: EndpointConfig
    __api_key: Optional[str]
    __stark_account: Optional[StarkPerpetualAccount]
    __session: Optional[aiohttp.ClientSession]
    __proxy_url: Optional[str]

    def __init__(
        self,
        endpoint_config: EndpointConfig,
        *,
        api_key: Optional[str] = None,
        stark_account: Optional[StarkPerpetualAccount] = None,
        proxy: Optional[str] = None,
    ):
        super().__init__()
        self.__endpoint_config = endpoint_config
        self.__api_key = api_key
        self.__stark_account = stark_account
        self.__session = None
        self.__proxy_url = proxy

    def _get_url(self, path: str, *, query: Optional[Dict] = None, **path_params) -> str:
        return get_url(f"{self.__endpoint_config.api_base_url}{path}", query=query, **path_params)

    def _get_endpoint_config(self) -> EndpointConfig:
        return self.__endpoint_config

    def _get_api_key(self):
        if not self.__api_key:
            raise X10Error("API key is not set")

        return self.__api_key

    def _get_stark_account(self):
        if not self.__stark_account:
            raise X10Error("Stark account is not set")

        return self.__stark_account

    async def get_session(self) -> aiohttp.ClientSession:
        if self.__session is None:
            created_session = aiohttp.ClientSession(timeout=CLIENT_TIMEOUT)
            self.__session = created_session

        return self.__session
    
    def _get_proxy_url(self) -> Optional[str]:
        """Get the proxy URL, removing authentication if present."""
        if not self.__proxy_url:
            return None
        
        parsed = urlparse(self.__proxy_url)
        if parsed.username and parsed.password:
            # Remove credentials from URL for aiohttp proxy parameter
            return f"{parsed.scheme}://{parsed.hostname}:{parsed.port}"
        
        return self.__proxy_url
    
    def _get_proxy_auth(self) -> Optional[BasicAuth]:
        """Extract authentication from proxy URL if present."""
        if not self.__proxy_url:
            return None
        
        parsed = urlparse(self.__proxy_url)
        if parsed.username and parsed.password:
            return BasicAuth(parsed.username, parsed.password)
        
        return None

    async def close_session(self):
        if self.__session:
            await self.__session.close()
            self.__session = None

from typing import Optional

from x10.perpetual.accounts import StarkPerpetualAccount
from x10.perpetual.configuration import EndpointConfig
from x10.perpetual.trading_client.base_module import BaseModule
from x10.utils.http import send_get_request
from x10.utils.model import X10BaseModel


class _SettingsModel(X10BaseModel):
    stark_ex_contract_address: str


class InfoModule(BaseModule):
    def __init__(self, endpoint_config: EndpointConfig, *, api_key: Optional[str] = None, stark_account: Optional[StarkPerpetualAccount] = None, proxy: Optional[str] = None):
        super().__init__(endpoint_config, api_key=api_key, stark_account=stark_account, proxy=proxy)

    async def get_settings(self):
        url = self._get_url("/info/settings")
        return await send_get_request(
            await self.get_session(), 
            url, 
            _SettingsModel,
            proxy=self._get_proxy_url(),
            proxy_auth=self._get_proxy_auth()
        )

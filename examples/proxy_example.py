#!/usr/bin/env python3
"""
Example demonstrating proxy support in the X10 SDK.

This example shows how to configure HTTP and HTTPS proxies for API calls.
"""
import asyncio
from x10.perpetual.configuration import TESTNET_CONFIG
from x10.perpetual.trading_client.trading_client import PerpetualTradingClient
from x10.perpetual.user_client.user_client import UserClient

async def main():
    # Example proxy URL with embedded authentication (your format)
    proxy_url = "http://for_tests:XYG4amP3MLotMAo@172.233.80.82:3128"
    
    # Example 1: Use proxy with PerpetualTradingClient
    trading_client = PerpetualTradingClient(
        endpoint_config=TESTNET_CONFIG,
        stark_account=None,  # No account for info-only requests
        proxy=proxy_url
    )
    
    try:
        # This request will now go through the configured proxy
        settings = await trading_client.info.get_settings()
        print(f"Settings retrieved through proxy: {settings}")
    except Exception as e:
        print(f"Error (expected if no proxy server running): {e}")
    finally:
        await trading_client.close()
    
    # Example 2: Use proxy with UserClient
    def get_private_key():
        return "0x1234567890abcdef"  # Replace with actual private key
    
    user_client = UserClient(
        endpoint_config=TESTNET_CONFIG,
        l1_private_key=get_private_key,
        proxy=proxy_url
    )
    
    try:
        # This request will also go through the proxy
        accounts = await user_client.get_accounts()
        print(f"Accounts retrieved through proxy: {accounts}")
    except Exception as e:
        print(f"Error (expected if no proxy server running or auth issues): {e}")
    finally:
        await user_client.close_session()

if __name__ == "__main__":
    asyncio.run(main())
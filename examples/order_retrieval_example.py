#!/usr/bin/env python3
"""
Example demonstrating the new order retrieval functions in AccountModule.

This example shows how to retrieve orders by Extended ID and by external ID.
"""
import asyncio
from x10.perpetual.configuration import TESTNET_CONFIG
from x10.perpetual.trading_client.trading_client import PerpetualTradingClient
from x10.perpetual.accounts import StarkPerpetualAccount

async def main():
    # You need to have a valid account with API key
    # Replace with your actual account details
    account = StarkPerpetualAccount(
        vault=123,  # Your vault ID
        l2_key="0x123...",  # Your L2 key
        api_key="your_api_key_here"  # Your API key
    )
    
    client = PerpetualTradingClient(
        endpoint_config=TESTNET_CONFIG,
        stark_account=account
    )
    
    try:
        # Example 1: Get order by Extended order ID
        order_id = 1784963886257016832  # Replace with actual order ID
        print(f"Retrieving order by ID: {order_id}")
        
        try:
            order_by_id = await client.account.get_order_by_id(order_id)
            print(f"Order found: {order_by_id.data}")
        except Exception as e:
            print(f"Error retrieving order by ID: {e}")
        
        # Example 2: Get orders by external ID (user-assigned ID)
        external_id = "my_custom_order_123"  # Replace with actual external ID
        print(f"\nRetrieving orders by external ID: {external_id}")
        
        try:
            orders_by_external_id = await client.account.get_order_by_external_id(external_id)
            if orders_by_external_id.data:
                print(f"Found {len(orders_by_external_id.data)} orders:")
                for order in orders_by_external_id.data:
                    print(f"  Order ID: {order.id}, Status: {order.status}")
            else:
                print("No orders found with that external ID")
        except Exception as e:
            print(f"Error retrieving orders by external ID: {e}")
            
        # Example 3: Demonstrate with recent open orders
        print(f"\nRetrieving open orders to get some IDs for testing:")
        try:
            open_orders = await client.account.get_open_orders()
            if open_orders.data:
                print(f"Found {len(open_orders.data)} open orders:")
                for order in open_orders.data[:3]:  # Show first 3
                    print(f"  Order ID: {order.id}, External ID: {order.external_id}, Status: {order.status}")
                    
                    # Test retrieving by ID
                    if order.id:
                        retrieved = await client.account.get_order_by_id(order.id)
                        print(f"    Retrieved by ID - Status: {retrieved.data.status}")
                    
                    # Test retrieving by external ID if available
                    if order.external_id:
                        retrieved_list = await client.account.get_order_by_external_id(order.external_id)
                        print(f"    Retrieved by external ID - Count: {len(retrieved_list.data)}")
            else:
                print("No open orders found")
        except Exception as e:
            print(f"Error retrieving open orders: {e}")
        
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
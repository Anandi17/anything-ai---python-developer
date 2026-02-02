import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import (
    validate_symbol, validate_side,
    validate_order_type, validate_quantity
)

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_symbol(args.symbol.upper())
        validate_side(args.side.upper())
        validate_order_type(args.type.upper(), args.price)
        validate_quantity(args.quantity)

        client = get_client()

        response = place_order(
            client,
            symbol=args.symbol.upper(),
            side=args.side.upper(),
            order_type=args.type.upper(),
            quantity=args.quantity,
            price=args.price
        )

        print("\n✅ ORDER SUCCESS")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")

    except Exception as e:
        print(f"\n❌ ORDER FAILED: {str(e)}")

if __name__ == "__main__":
    main()

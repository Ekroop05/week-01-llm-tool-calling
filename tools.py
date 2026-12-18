from orders import orders


def lookup_order_status(order_id: str) -> dict:
    """
    Look up the current shipping status of an order by its ID.
    """

    order = orders.get(order_id)

    if order:
        return {
            "found": True,
            "order_details": order
        }

    return {
        "found": False,
        "message": f"Order {order_id} was not found."
    }

if __name__ == "__main__":

    print("Known order:")
    print(lookup_order_status("A123"))

    print("\nUnknown order:")
    print(lookup_order_status("A999"))
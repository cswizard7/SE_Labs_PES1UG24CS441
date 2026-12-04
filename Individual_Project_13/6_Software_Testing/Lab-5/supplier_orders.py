"""Track supplier purchase orders and their delivery status."""

import sqlite3


def create_connection():
    """Create an in-memory database and initialize the orders table."""
    connection = sqlite3.connect(":memory:")
    connection.execute(
        """
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            supplier TEXT,
            item TEXT,
            quantity INTEGER,
            received INTEGER
        )
        """
    )
    return connection


def place_order(connection, supplier, item, quantity, order_total):
    """Place an order and return the updated total quantity."""
    connection.execute(
        """
        INSERT INTO orders (supplier, item, quantity, received)
        VALUES (?, ?, ?, 0)
        """,
        (supplier, item, quantity),
    )
    return order_total + quantity


def mark_received(connection, order_id, remarks):
    """Mark an order as received and store its delivery remarks."""
    connection.execute(
        "UPDATE orders SET received = 1 WHERE id = ?",
        (order_id,),
    )
    return remarks


def notify_warehouse(supplier):
    """Print a warehouse notification for the given supplier."""
    print(f"notifying warehouse about {supplier}")


def cleanup(connection):
    """Delete orders that have been received."""
    connection.execute("DELETE FROM orders WHERE received = 1")


def pending_count(connection):
    """Return the number of orders that are still pending."""
    result = connection.execute(
        "SELECT COUNT(*) FROM orders WHERE received = 0"
    )
    return result.fetchone()[0]


def main():
    """Run a short demonstration of the purchase-order tracker."""
    connection = create_connection()
    order_total = 0

    order_total = place_order(
        connection, "Acme Steel", "rods", 40, order_total
    )
    order_total = place_order(
        connection, "Bolt Co", "bolts", 500, order_total
    )
    mark_received(connection, 1, "ok")
    notify_warehouse("Acme")
    print(pending_count(connection), order_total)
    cleanup(connection)
    connection.close()


if __name__ == "__main__":
    main()

# Andrew Friedrich
# CSC500-1 - Introduction to Programming
# Module 4 Critical Thinking Assignment
# Online Shopping Cart


class ItemToPurchase:
    """Represents a single item a customer wants to purchase."""

    def __init__(self):
        # Default constructor initializes attributes to required defaults
        self.item_name = "none"
        self.item_price = 0.0
        self.item_quantity = 0

    def print_item_cost(self):
        """Print the item in the format: name qty @ $price = $total"""
        total = self.item_price * self.item_quantity
        # Use :g formatting so whole-number floats display cleanly
        # (e.g., 3.0 prints as "3", but 3.50 still prints as "3.5")
        price_str = f"{self.item_price:g}"
        total_str = f"{total:g}"
        print(f"{self.item_name} {self.item_quantity} @ ${price_str} = ${total_str}")


def prompt_for_item(item_label):
    """Prompt the user for an item's details and return a populated ItemToPurchase."""
    item = ItemToPurchase()
    print(item_label)
    print("Enter the item name:")
    item.item_name = input()
    print("Enter the item price:")
    item.item_price = float(input())
    print("Enter the item quantity:")
    item.item_quantity = int(input())
    return item


def main():
    # Step 2: Prompt user for two items
    item1 = prompt_for_item("Item 1")
    print()
    item2 = prompt_for_item("Item 2")

    # Step 3: Print total cost summary
    print()
    print("TOTAL COST")
    item1.print_item_cost()
    item2.print_item_cost()

    total_cost = (item1.item_price * item1.item_quantity) + \
                 (item2.item_price * item2.item_quantity)
    total_str = f"{total_cost:g}"
    print(f"Total: ${total_str}")


if __name__ == "__main__":
    main()

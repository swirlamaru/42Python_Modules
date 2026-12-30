import sys


def get_total_qty(inventory: dict[str, int]) -> int:
    total = 0
    for item in inventory:
        total += inventory[item]
    return total


def display_inventory(inventory: dict[str, int]) -> None:
    print("{", end="")
    i = 0
    for item in inventory:
        print(f"'{item}': {inventory[item]}", end="")
        if (len(inventory) > 1 and i != len(inventory) - 1):
            print(", ", end="")
        i += 1
    print("}")


def parse_arg(inventory: dict[str, int], raw: str) -> dict[str, int]:
    raw_inv = raw.split(":")
    name = ""
    qty = -1
    try:
        name = raw_inv[0].strip()
        if (len(raw_inv) > 1):
            qty = int(raw_inv[1].strip())
        else:
            print(f"Error - invalid parameter '{raw_inv[0]}'")
            return inventory
    except ValueError:
        print(f"Invalid parameter - {raw_inv}")
    try:
        if (name in inventory):
            print(f"Redundant item '{name}' - discarding")
        elif (qty != -1):
            inventory.update({name: qty})
        return inventory
    except TypeError:
        print(f"Invalid parameter - {raw_inv}")

    return inventory


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}
    if (len(sys.argv) > 1):
        i = 0
        while (i < len(sys.argv)):
            if (i != 0):
                inventory = parse_arg(inventory, sys.argv[i])
            i += 1
        print("Got inventory: ", end="")
        display_inventory(inventory)
        inventory_list = list(inventory.keys())
        i = 0
        print("Item List: [", end="")
        for item in inventory_list:
            print(f"'{item}'", end="")
            if (len(inventory_list) > 1 and i != len(inventory_list) - 1):
                print(", ", end="")
            i += 1
        print("]")

        print(f"Total quantity of the {len(inventory_list)} ", end="")
        total = get_total_qty(inventory)
        print(f"items: {total}")
        for item in inventory:
            percentage = round(inventory[item] * 100 / total, 1)
            print(f"Item \"{item}\" represents {percentage}%")
        item_name = ""
        most_qty = -1
        for item in inventory.keys():
            if (inventory[item] > most_qty):
                most_qty = inventory[item]
                item_name = item
        print(f"Item most abundant: {item_name} with {most_qty}")

        least_name = inventory_list[0]
        least_qty = inventory[least_name]
        for item in inventory.keys():
            if (inventory[item] < least_qty):
                least_qty = inventory[item]
                least_name = item
        print(f"Item least abundant: {least_name} with {least_qty}")
        inventory.update({"magic_item": 1})
        print("Updated inventory: ", end="")
        display_inventory(inventory)
    else:
        print("No items provided, format: <item_name>:<quantity>")

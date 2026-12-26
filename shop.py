"""작은 가게 명령줄 예제."""
import json
import pathlib
import sys

CART = pathlib.Path("cart.json")
ITEMS = {
    "mug": {"name": "머그컵", "price": 12000, "stock": 3},
    "pen": {"name": "볼펜", "price": 1500, "stock": 0},
    "bag": {"name": "가방", "price": 39000, "stock": 5},
    "note": {"name": "공책", "price": 4000, "stock": 8},
}


def load_cart():
    return json.loads(CART.read_text()) if CART.exists() else {}


def add(cart, item_id, qty=1):
    if item_id not in ITEMS:
        raise ValueError(f"없는 상품이에요: {item_id}")
    if ITEMS[item_id]["stock"] <= 0:
        raise ValueError(f"품절이라 담을 수 없어요: {ITEMS[item_id]['name']}")
    cart[item_id] = cart.get(item_id, 0) + qty
    return cart


def total(cart):
    return sum(ITEMS[i]["price"] * q for i, q in cart.items())


def list_items(sort=None):
    items = list(ITEMS.items())
    if sort == "price":
        items.sort(key=lambda pair: pair[1]["price"])
    return items


def main(argv):
    if argv in (["list"], ["list", "--sort", "price"]):
        for item_id, item in list_items(argv[2] if len(argv) == 3 else None):
            print(f"{item_id}\t{item['name']}\t{item['price']}원")
    elif argv[:1] == ["add"] and len(argv) == 2:
        try:
            cart = add(load_cart(), argv[1])
        except ValueError as e:
            print(e, file=sys.stderr)
            return 1
        CART.write_text(json.dumps(cart))
        print(f"담았어요: {ITEMS[argv[1]]['name']}")
    elif argv[:1] == ["cart"]:
        cart = load_cart()
        for item_id, qty in cart.items():
            print(f"{ITEMS[item_id]['name']} x {qty}")
        print(f"합계 {total(cart)}원")
    else:
        print("명령: list [--sort price], add <상품>, cart", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

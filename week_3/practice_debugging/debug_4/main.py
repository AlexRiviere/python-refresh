from cart import Cart


def main():
    cart = Cart()
    cart.add_item("mug", 2)
    cart.add_item("notebook", 3)
    cart.add_item("backpack", 1)
    cart.apply_code("SAVE20")

    receipt = cart.checkout()
    print("Receipt")
    print("-------")
    print(f"Subtotal: ${receipt['subtotal']:.2f}")
    print(f"Tax:      ${receipt['tax']:.2f}")
    print(f"Total:    ${receipt['total']:.2f}")


if __name__ == "__main__":
    main()

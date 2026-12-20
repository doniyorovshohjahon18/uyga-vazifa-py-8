def order_info(product, price, count=1, delivery=15000):
    products_total = price * count
    total_payment = products_total + delivery

    return (
        f"Mahsulot: {product}\n"
        f"Bitta narxi: {price}\n"
        f"Soni: {count}\n"
        f"Mahsulotlar jami: {products_total}\n"
        f"Yetkazib berish: {delivery}\n"
        f"Umumiy to'lov: {total_payment}"
    )


print(order_info("Klaviatura", 100000, 2))

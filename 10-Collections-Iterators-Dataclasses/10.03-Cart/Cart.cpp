class Cart {
    constructor() {
        this.items = [];
    }

    add(name, price, qty) {
        this.items.push({
            name: name,
            price: price,
            qty: qty
        });
    }

    total() {
        return this.items.reduce(
            (sum, item) => sum + item.price * item.qty,
            0
        );
    }
}

let cart1 = new Cart();
let cart2 = new Cart();

cart1.add("Телефон", 10000, 1);
cart1.add("Навушники", 1000, 2);

cart2.add("Ноутбук", 25000, 1);

console.log("Перший візок:", cart1.items);
console.log("Другий візок:", cart2.items);

console.log("Сума першого:", cart1.total());
console.log("Сума другого:", cart2.total());

// Перевірка незалежності списків
console.log("Спільний список:", cart1.items === cart2.items);

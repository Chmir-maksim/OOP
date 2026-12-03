// ===============================
// PRODUCT FACTORY
// ===============================

class Product {
    constructor(name, price, vat) {
        this.name = name;
        this.price = price;
        this.vat = vat;
    }

    finalPrice() {
        return this.price * (1 + this.vat);
    }
}

class ProductFactory {
    static create(type, name, price) {
        if (type === "book") {
            return new Product(name, price, 0.07);
        }

        if (type === "electronics") {
            return new Product(name, price, 0.20);
        }

        throw new Error("Невідомий тип товару");
    }
}

// ===============================
// CART + OBSERVER
// ===============================

class Cart {
    constructor() {
        this.items = [];
        this.listeners = [];
    }

    attach(listener) {
        this.listeners.push(listener);
    }

    notify() {
        for (const listener of this.listeners) {
            listener.update(this);
        }
    }

    add(product) {
        this.items.push(product);
        this.notify();
    }

    remove(product) {
        const index = this.items.indexOf(product);

        if (index !== -1) {
            this.items.splice(index, 1);
            this.notify();
        }
    }

    total() {
        return this.items.reduce(
            (sum, item) => sum + item.finalPrice(),
            0
        );
    }
}

class CartObserver {
    update(cart) {
        console.log(
            "Кошик змінено. Товарів:",
            cart.items.length
        );
    }
}

// ===============================
// STRATEGY — ЗНИЖКИ
// ===============================

class NoDiscount {
    calculate(amount) {
        return amount;
    }
}

class RegularDiscount {
    calculate(amount) {
        return amount * 0.95;
    }
}

class VipDiscount {
    calculate(amount) {
        return amount * 0.80;
    }
}

class DiscountCalculator {
    constructor(strategy) {
        this.strategy = strategy;
    }

    calculate(amount) {
        return this.strategy.calculate(amount);
    }
}

// ===============================
// DECORATOR — ПАКУВАННЯ
// ===============================

class PackagingDecorator {
    constructor(cart) {
        this.cart = cart;
    }

    total() {
        return this.cart.total() + 50;
    }
}

// ===============================
// COMMAND — ІСТОРІЯ
// ===============================

class AddCommand {
    constructor(cart, product) {
        this.cart = cart;
        this.product = product;
    }

    execute() {
        this.cart.add(this.product);
    }

    undo() {
        this.cart.remove(this.product);
    }
}

class RemoveCommand {
    constructor(cart, product) {
        this.cart = cart;
        this.product = product;
    }

    execute() {
        this.cart.remove(this.product);
    }

    undo() {
        this.cart.add(this.product);
    }
}

class History {
    constructor() {
        this.undoStack = [];
        this.redoStack = [];
    }

    execute(command) {
        command.execute();

        this.undoStack.push(command);
        this.redoStack = [];
    }

    undo() {
        if (!this.undoStack.length) return;

        const command = this.undoStack.pop();

        command.undo();
        this.redoStack.push(command);
    }

    redo() {
        if (!this.redoStack.length) return;

        const command = this.redoStack.pop();

        command.execute();
        this.undoStack.push(command);
    }
}

// ===============================
// ПЕРЕВІРКА МАГАЗИНУ
// ===============================

const book = ProductFactory.create(
    "book",
    "JavaScript",
    500
);

const laptop = ProductFactory.create(
    "electronics",
    "Ноутбук",
    30000
);

const cart = new Cart();
const observer = new CartObserver();

cart.attach(observer);

const history = new History();

// Додавання товарів
history.execute(new AddCommand(cart, book));
history.execute(new AddCommand(cart, laptop));

console.log("Сума товарів:", cart.total());

// Застосування знижки
const discount = new DiscountCalculator(
    new VipDiscount()
);

console.log(
    "Сума зі знижкою:",
    discount.calculate(cart.total())
);

// Пакування
const packagedCart = new PackagingDecorator(cart);

console.log(
    "Сума з пакуванням:",
    packagedCart.total()
);

// Undo
history.undo();

console.log("Після Undo:", cart.total());

// Redo
history.redo();

console.log("Після Redo:", cart.total());

class Pizza {
    constructor(size, sauce, toppings) {
        this.size = size;
        this.sauce = sauce;
        this.toppings = Object.freeze([...toppings]);

        Object.freeze(this);
    }

    toString() {
        return `${this.size} піца, соус: ${this.sauce}, добавки: ${this.toppings.join(", ")}`;
    }
}

class PizzaBuilder {
    constructor() {
        this._size = null;
        this._sauce = null;
        this._toppings = [];
    }

    size(value) {
        this._size = value;
        return this;
    }

    sauce(value) {
        this._sauce = value;
        return this;
    }

    topping(value) {
        this._toppings.push(value);
        return this;
    }

    build() {
        if (!this._size || !this._sauce) {
            throw new Error("Необхідно вказати розмір і соус");
        }

        return new Pizza(
            this._size,
            this._sauce,
            this._toppings
        );
    }
}

class PizzaDirector {
    constructor(builder) {
        this.builder = builder;
    }

    margherita() {
        return this.builder
            .size("Середня")
            .sauce("Томатний")
            .topping("Сир")
            .topping("Помідори")
            .build();
    }

    pepperoni() {
        return this.builder
            .size("Велика")
            .sauce("Томатний")
            .topping("Сир")
            .topping("Пепероні")
            .build();
    }
}

// Перевірка
const pizza1 = new PizzaBuilder()
    .size("Мала")
    .sauce("Вершковий")
    .topping("Гриби")
    .topping("Сир")
    .build();

console.log(pizza1.toString());

const director = new PizzaDirector(new PizzaBuilder());

console.log(director.margherita().toString());
console.log(director.pepperoni().toString());

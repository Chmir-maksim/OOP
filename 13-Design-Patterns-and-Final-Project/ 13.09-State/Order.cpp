class InvalidTransition extends Error {
    constructor(message) {
        super(message);
        this.name = "InvalidTransition";
    }
}

class New {
    pay(order) {
        order.state = new Paid();
    }

    cancel(order) {
        order.cancelled = true;
    }
}

class Paid {
    ship(order) {
        order.state = new Shipped();
    }

    cancel(order) {
        order.cancelled = true;
    }
}

class Shipped {
    deliver(order) {
        order.state = new Delivered();
    }
}

class Delivered {}

class Order {
    constructor() {
        this.state = new New();
        this.cancelled = false;
    }

    pay() {
        if (!this.state.pay) {
            throw new InvalidTransition("Не можна оплатити");
        }

        this.state.pay(this);
    }

    ship() {
        if (!this.state.ship) {
            throw new InvalidTransition("Не можна відправити");
        }

        this.state.ship(this);
    }

    deliver() {
        if (!this.state.deliver) {
            throw new InvalidTransition("Не можна доставити");
        }

        this.state.deliver(this);
    }

    cancel() {
        if (!this.state.cancel) {
            throw new InvalidTransition("Скасування заборонено");
        }

        this.state.cancel(this);
    }

    status() {
        return this.cancelled
            ? "Cancelled"
            : this.state.constructor.name;
    }
}

// Перевірка
const order = new Order();

console.log(order.status());

order.pay();
console.log(order.status());

order.ship();
console.log(order.status());

order.deliver();
console.log(order.status());

// Перевірка забороненого переходу
try {
    order.cancel();
} catch (error) {
    console.log(error.name + ": " + error.message);
}

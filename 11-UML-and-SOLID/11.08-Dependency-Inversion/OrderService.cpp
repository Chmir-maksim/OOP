class OrderRepository {
    save(order) {
        throw new Error("Метод save не реалізований");
    }
}

class Notifier {
    send(message) {
        throw new Error("Метод send не реалізований");
    }
}

class InMemoryRepository extends OrderRepository {
    constructor() {
        super();
        this.orders = [];
    }

    save(order) {
        this.orders.push(order);
    }
}

class FakeNotifier extends Notifier {
    constructor() {
        super();
        this.messages = [];
    }

    send(message) {
        this.messages.push(message);
    }
}

class OrderService {
    constructor(repository, notifier) {
        this.repository = repository;
        this.notifier = notifier;
    }

    createOrder(order) {
        this.repository.save(order);
        this.notifier.send("Замовлення створено");
    }
}

// Тест
const repository = new InMemoryRepository();
const notifier = new FakeNotifier();

const service = new OrderService(repository, notifier);

service.createOrder({
    id: 1,
    product: "Ноутбук",
    price: 30000
});

console.log("Замовлення:", repository.orders);
console.log("Повідомлення:", notifier.messages);

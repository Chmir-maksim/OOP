class Adult {
    price(base) {
        return base;
    }
}

class Child {
    price(base) {
        return base * 0.5;
    }
}

class Senior {
    price(base) {
        return base * 0.7;
    }
}

// Нова категорія
class Group {
    constructor(size) {
        this.size = size;
    }

    price(base) {
        return base * 0.9;
    }
}

function total(tickets, base) {
    return tickets.reduce(
        (sum, ticket) => sum + ticket.price(base),
        0
    );
}

// Перевірка
const tickets = [
    new Adult(),
    new Child(),
    new Senior(),
    new Group(5)
];

console.log("Загальна вартість:", total(tickets, 200), "грн");

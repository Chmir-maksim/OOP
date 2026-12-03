// Session — керує сеансом та доступністю місць
class Session {
    constructor(title, seats, price) {
        this.title = title;
        this.seats = new Set(seats);
        this.price = price;
        this.booked = new Set();
    }

    book(seat) {
        if (!this.seats.has(seat)) {
            throw new Error("Такого місця не існує");
        }

        if (this.booked.has(seat)) {
            throw new Error("Місце вже зайняте");
        }

        this.booked.add(seat);
    }
}

// Правило стандартної ціни
class Standard extends Object {
    calculate(session) {
        return session.price;
    }
}

// VIP-правило
class Vip {
    calculate(session) {
        return session.price * 1.5;
    }
}

// Booking — бронювання
class Booking {
    constructor(session, seat, price) {
        this.session = session;
        this.seat = seat;
        this.price = price;
    }
}

// Репозиторій бронювань
class BookingRepository {
    constructor() {
        this.bookings = [];
    }

    save(booking) {
        this.bookings.push(booking);
    }

    all() {
        return this.bookings;
    }
}

// Контролер
class BookingController {
    constructor(repository) {
        this.repository = repository;
    }

    book(session, seat, priceRule) {
        try {
            session.book(seat);

            const price = priceRule.calculate(session);

            const booking = new Booking(
                session,
                seat,
                price
            );

            this.repository.save(booking);

            return {
                ok: true,
                booking: booking
            };

        } catch (error) {
            return {
                ok: false,
                error: error.message
            };
        }
    }
}

// Перевірка
const session = new Session(
    "Аватар",
    ["A1", "A2", "A3", "B1", "B2"],
    200
);

const repository = new BookingRepository();
const controller = new BookingController(repository);

console.log(
    controller.book(session, "A1", new Standard())
);

console.log(
    controller.book(session, "A2", new Vip())
);

// Спроба забронювати зайняте місце
console.log(
    controller.book(session, "A1", new Standard())
);

// Спроба забронювати неіснуюче місце
console.log(
    controller.book(session, "Z9", new Standard())
);

console.log("Усі бронювання:", repository.all());

/*
Таблиця відповідальності → клас → принцип GRASP

1. Керування сеансом і місцями → Session → Information Expert
2. Створення бронювання → Booking → Creator
3. Обробка запитів → BookingController → Controller
4. Збереження бронювань → BookingRepository → Pure Fabrication
5. Розрахунок ціни → Standard, Vip → Polymorphism
6. Взаємодія між класами → BookingController → Indirection
7. Незалежність правил ціни → PriceRule → Protected Variations
*/

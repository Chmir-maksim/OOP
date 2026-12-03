class Circle {
    constructor(radius) {
        this.radius = radius;
    }

    area() {
        return Math.PI * this.radius ** 2;
    }
}

class Rectangle {
    constructor(width, height) {
        this.width = width;
        this.height = height;
    }

    area() {
        return this.width * this.height;
    }
}

class Square {
    constructor(side) {
        this.side = side;
    }

    area() {
        return this.side ** 2;
    }
}

class ShapeFactory {
    constructor() {
        this.registry = new Map();

        this.register("circle", radius => new Circle(radius));
        this.register("rect", (w, h) => new Rectangle(w, h));
        this.register("square", side => new Square(side));
    }

    register(kind, creator) {
        this.registry.set(kind, creator);
    }

    create(kind, ...args) {
        const creator = this.registry.get(kind);

        if (!creator) {
            throw new Error("ValueError: невідомий тип фігури");
        }

        return creator(...args);
    }
}

// Перевірка
const factory = new ShapeFactory();

const circle = factory.create("circle", 5);
const rectangle = factory.create("rect", 4, 6);
const square = factory.create("square", 5);

console.log("Коло:", circle.area());
console.log("Прямокутник:", rectangle.area());
console.log("Квадрат:", square.area());

// Додавання нового типу без зміни фабрики
factory.register("triangle", (a, h) => ({
    area: () => a * h / 2
}));

const triangle = factory.create("triangle", 6, 4);

console.log("Трикутник:", triangle.area());

class Shape {
    area() {
        throw new Error("Метод area() потрібно реалізувати");
    }
}

class Rectangle extends Shape {
    constructor(width, height) {
        super();

        this.width = width;
        this.height = height;

        Object.freeze(this);
    }

    area() {
        return this.width * this.height;
    }
}

class Square extends Shape {
    constructor(side) {
        super();

        this.side = side;

        Object.freeze(this);
    }

    area() {
        return this.side * this.side;
    }
}

function calculateArea(shape) {
    return shape.area();
}

// Перевірка
const rectangle = new Rectangle(5, 4);
const square = new Square(5);

console.log("Площа прямокутника:", calculateArea(rectangle));
console.log("Площа квадрата:", calculateArea(square));

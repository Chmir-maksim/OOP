
class Point {
    constructor(x, y) {
        this.x = x;
        this.y = y;
    }

    toString() {
        return `Point(${this.x}, ${this.y})`;
    }
}

class Student {
    constructor(name, group = "CS-21", grades = []) {
        this.name = name;
        this.group = group;
        this.grades = [...grades];
    }
}

let points = [
    new Point(5, 2),
    new Point(1, 4),
    new Point(3, 1)
];

// Сортування точок
points.sort((a, b) => a.x - b.x || a.y - b.y);

console.log("Відсортовані точки:");
console.log(points);

// Перевірка рівності
let p1 = new Point(2, 3);
let p2 = new Point(2, 3);

console.log("Рівність:", p1.x === p2.x && p1.y === p2.y);

// Створення студента
let student = new Student("Максим");

console.log(student);

// Копіювання об'єкта
let student2 = { ...student, name: "Андрій" };

console.log("Копія:", student2);

// Аналог asdict
console.log("Об'єкт:", { ...student });

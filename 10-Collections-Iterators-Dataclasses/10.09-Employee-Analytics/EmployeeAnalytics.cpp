class Employee {
    constructor(name, dept, salary) {
        this.name = name;
        this.dept = dept;
        this.salary = salary;
    }
}

// Сортування за відділами
function sortByDept(items) {
    return [...items].sort((a, b) =>
        a.dept.localeCompare(b.dept)
    );
}

// Сортування зарплати за спаданням
function sortBySalary(items) {
    return [...items].sort((a, b) =>
        b.salary - a.salary
    );
}

// Групування
function group_by(items, key) {
    let groups = {};

    for (let item of items) {
        let value = item[key];

        if (!groups[value]) {
            groups[value] = [];
        }

        groups[value].push(item);
    }

    return groups;
}

// Найкращі N працівників
function top_n(items, n) {
    return sortBySalary(items).slice(0, n);
}

// Загальна зарплата відділів
function dept_totals(items) {
    let totals = {};

    for (let item of items) {
        totals[item.dept] =
            (totals[item.dept] || 0) + item.salary;
    }

    return totals;
}

let employees = [
    new Employee("Максим", "IT", 30000),
    new Employee("Андрій", "HR", 20000),
    new Employee("Олег", "IT", 40000),
    new Employee("Іван", "HR", 25000)
];

console.log("За відділами:", sortByDept(employees));

console.log("За зарплатою:", sortBySalary(employees));

console.log("Групування:", group_by(employees, "dept"));

console.log("Топ 2:", top_n(employees, 2));

console.log("Сума зарплат:", dept_totals(employees));

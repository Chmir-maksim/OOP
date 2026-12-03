// Стратегії зарплати
class SalaryStrategy {
    calculate(baseSalary) {
        return baseSalary;
    }
}

class ManagerSalary extends SalaryStrategy {
    calculate(baseSalary) {
        return baseSalary * 1.5;
    }
}

class DeveloperSalary extends SalaryStrategy {
    calculate(baseSalary) {
        return baseSalary * 1.3;
    }
}

class WorkerSalary extends SalaryStrategy {
    calculate(baseSalary) {
        return baseSalary;
    }
}

// Працівник
class Employee {
    constructor(name, baseSalary, strategy) {
        this.name = name;
        this.baseSalary = baseSalary;
        this.strategy = strategy;
    }
}

// Репозиторій
class EmployeeRepository {
    save(employee) {
        throw new Error("Метод save не реалізований");
    }
}

class MemoryEmployeeRepository extends EmployeeRepository {
    constructor() {
        super();
        this.employees = [];
    }

    save(employee) {
        this.employees.push(employee);
    }
}

// Форматувальник
class PayslipFormatter {
    format(employee, salary) {
        return `
Розрахунковий лист
Працівник: ${employee.name}
Базова зарплата: ${employee.baseSalary}
Нараховано: ${salary}
`;
    }
}

// Сервіс Payroll
class Payroll {
    constructor(repository, formatter) {
        this.repository = repository;
        this.formatter = formatter;
    }

    process(employee) {
        const salary = employee.strategy.calculate(
            employee.baseSalary
        );

        this.repository.save(employee);

        return this.formatter.format(employee, salary);
    }
}

// Перевірка
const repo = new MemoryEmployeeRepository();
const formatter = new PayslipFormatter();

const payroll = new Payroll(repo, formatter);

const employee = new Employee(
    "Максим",
    20000,
    new DeveloperSalary()
);

console.log(payroll.process(employee));

console.log("Працівники в базі:", repo.employees);

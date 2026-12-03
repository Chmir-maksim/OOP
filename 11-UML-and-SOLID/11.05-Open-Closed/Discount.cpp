class Discount {
    calculate(amount) {
        return amount;
    }
}

class RegularDiscount extends Discount {
    calculate(amount) {
        return amount * 0.95;
    }
}

class VipDiscount extends Discount {
    calculate(amount) {
        return amount * 0.80;
    }
}

class StudentDiscount extends Discount {
    calculate(amount) {
        return amount * 0.90;
    }
}

// Нова стратегія
class EmployeeDiscount extends Discount {
    calculate(amount) {
        return amount * 0.70;
    }
}

class PriceCalculator {
    constructor(discount) {
        this.discount = discount;
    }

    price(amount) {
        return this.discount.calculate(amount);
    }
}

// Перевірка
const regular = new PriceCalculator(new RegularDiscount());
const vip = new PriceCalculator(new VipDiscount());
const student = new PriceCalculator(new StudentDiscount());
const employee = new PriceCalculator(new EmployeeDiscount());

console.log("Звичайний:", regular.price(1000));
console.log("VIP:", vip.price(1000));
console.log("Студент:", student.price(1000));
console.log("Працівник:", employee.price(1000));

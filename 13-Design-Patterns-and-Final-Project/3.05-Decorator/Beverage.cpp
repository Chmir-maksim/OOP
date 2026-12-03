class Beverage {
    description() {
        return "Напій";
    }

    cost() {
        return 0;
    }
}

class Espresso extends Beverage {
    description() {
        return "Еспресо";
    }

    cost() {
        return 50;
    }
}

class Tea extends Beverage {
    description() {
        return "Чай";
    }

    cost() {
        return 30;
    }
}

// Базовий декоратор
class BeverageDecorator extends Beverage {
    constructor(beverage) {
        super();
        this.beverage = beverage;
    }
}

class Milk extends BeverageDecorator {
    description() {
        return this.beverage.description() + " + молоко";
    }

    cost() {
        return this.beverage.cost() + 10;
    }
}

class Sugar extends BeverageDecorator {
    description() {
        return this.beverage.description() + " + цукор";
    }

    cost() {
        return this.beverage.cost() + 5;
    }
}

class Caramel extends BeverageDecorator {
    description() {
        return this.beverage.description() + " + карамель";
    }

    cost() {
        return this.beverage.cost() + 15;
    }
}

// Перевірка
let drink = new Espresso();

drink = new Milk(drink);
drink = new Sugar(drink);
drink = new Sugar(drink);
drink = new Caramel(drink);

console.log("Напій:", drink.description());
console.log("Ціна:", drink.cost(), "грн");

// Інший порядок
let tea = new Caramel(new Milk(new Tea()));

console.log(tea.description());
console.log("Ціна:", tea.cost(), "грн");

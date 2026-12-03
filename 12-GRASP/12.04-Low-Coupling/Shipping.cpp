class City {
    constructor(name) {
        this.name = name;
    }
}

class Address {
    constructor(street, city) {
        this.street = street;
        this.city = city;
    }

    city_name() {
        return this.city.name;
    }
}

class Customer {
    constructor(name, address) {
        this.name = name;
        this.address = address;
    }

    city_name() {
        return this.address.city_name();
    }
}

class Shipping {
    cost(customer) {
        if (customer.city_name() === "Київ") {
            return 100;
        }

        return 200;
    }
}

// Перевірка
const city = new City("Київ");
const address = new Address("Хрещатик", city);
const customer = new Customer("Максим", address);

const shipping = new Shipping();

console.log("Доставка:", shipping.cost(customer), "грн");

// Інший об'єкт із таким самим методом
const anotherCustomer = {
    city_name() {
        return "Львів";
    }
};

console.log("Доставка:", shipping.cost(anotherCustomer), "грн");

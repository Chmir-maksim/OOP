class Invoice {
    constructor(number, amount) {
        this.number = number;
        this.amount = amount;
    }
}

class InvoiceRepository {
    constructor() {
        this.invoices = new Map();
    }

    save(invoice) {
        this.invoices.set(invoice.number, invoice);
    }

    find(number) {
        return this.invoices.get(number) || null;
    }

    total_amount() {
        let total = 0;

        for (const invoice of this.invoices.values()) {
            total += invoice.amount;
        }

        return total;
    }
}

// Перевірка
const repository = new InvoiceRepository();

repository.save(new Invoice("INV001", 1000));
repository.save(new Invoice("INV002", 2000));

console.log("Рахунок:", repository.find("INV001"));

console.log("Загальна сума:", repository.total_amount());

// Повторне збереження замінює старий запис
repository.save(new Invoice("INV001", 1500));

console.log("Оновлений рахунок:", repository.find("INV001"));
console.log("Нова сума:", repository.total_amount());

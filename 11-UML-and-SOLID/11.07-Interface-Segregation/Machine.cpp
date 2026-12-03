class Printer {
    print(document) {
        throw new Error("Метод print не реалізований");
    }
}

class Scanner {
    scan() {
        throw new Error("Метод scan не реалізований");
    }
}

class FaxSender {
    fax(document) {
        throw new Error("Метод fax не реалізований");
    }
}

// Старий принтер
class OldPrinter extends Printer {
    print(document) {
        console.log("Друк документа:", document);
    }
}

// Багатофункціональний пристрій
class MultiFunction extends Printer {
    print(document) {
        console.log("Друк:", document);
    }

    scan() {
        console.log("Сканування документа");
    }

    fax(document) {
        console.log("Відправка факсу:", document);
    }
}

// Функція використовує тільки друк
function run_print_job(printer) {
    printer.print("Документ №1");
}

// Перевірка
const oldPrinter = new OldPrinter();
const device = new MultiFunction();

run_print_job(oldPrinter);
run_print_job(device);

device.scan();
device.fax("Документ №2");

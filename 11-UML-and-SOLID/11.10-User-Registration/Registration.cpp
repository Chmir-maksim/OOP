// Абстракція Validator
class Validator {
    validate(user) {
        throw new Error("Метод validate не реалізований");
    }
}

// Перевірка імені
class NameValidator extends Validator {
    validate(user) {
        if (!user.name || user.name.length < 2) {
            throw new Error("Некоректне ім'я");
        }
    }
}

// Перевірка електронної пошти
class EmailValidator extends Validator {
    validate(user) {
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(user.email)) {
            throw new Error("Некоректна електронна пошта");
        }
    }
}

// Абстракція репозиторію
class UserRepository {
    save(user) {
        throw new Error("Метод save не реалізований");
    }
}

// Репозиторій у пам'яті
class InMemoryUserRepository extends UserRepository {
    constructor() {
        super();
        this.users = [];
    }

    save(user) {
        this.users.push(user);
    }
}

// Абстракція сповіщення
class Notifier {
    send(user) {
        throw new Error("Метод send не реалізований");
    }
}

// Тестове сповіщення
class FakeNotifier extends Notifier {
    constructor() {
        super();
        this.messages = [];
    }

    send(user) {
        this.messages.push(
            `Користувач ${user.name} зареєстрований`
        );
    }
}

// Сервіс реєстрації
class RegistrationService {
    constructor(validators, repository, notifier) {
        this.validators = validators;
        this.repository = repository;
        this.notifier = notifier;
    }

    register(user) {
        // Перевірка всіх правил
        for (const validator of this.validators) {
            validator.validate(user);
        }

        // Збереження
        this.repository.save(user);

        // Сповіщення
        this.notifier.send(user);

        return "Реєстрація успішна";
    }
}

// Тест
const validators = [
    new NameValidator(),
    new EmailValidator()
];

const userRepository = new InMemoryUserRepository();
const notifier = new FakeNotifier();

const registration = new RegistrationService(
    validators,
    userRepository,
    notifier
);

const user = {
    name: "Максим",
    email: "maksym@gmail.com"
};

try {
    console.log(registration.register(user));

    console.log("Користувачі:", userRepository.users);

    console.log("Сповіщення:", notifier.messages);

} catch (error) {
    console.log("Помилка:", error.message);
}

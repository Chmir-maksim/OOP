class TodoList {
    constructor() {
        this.tasks = [];
    }

    add(text) {
        this.tasks.push({
            text: text,
            done: false
        });
    }

    complete(index) {
        if (index < 1 || index > this.tasks.length) {
            throw new Error("Завдання не знайдено");
        }

        this.tasks[index - 1].done = true;
    }

    list() {
        return this.tasks;
    }
}

class TodoController {
    constructor(model) {
        this.model = model;
    }

    handle(command) {
        const parts = command.trim().split(" ");
        const action = parts[0];

        if (action === "add") {
            const text = parts.slice(1).join(" ");

            if (!text) return "Введіть текст завдання";

            this.model.add(text);
            return "Завдання додано";
        }

        if (action === "done") {
            try {
                this.model.complete(Number(parts[1]));
                return "Завдання виконано";
            } catch (error) {
                return error.message;
            }
        }

        if (action === "list") {
            return this.model.list()
                .map((task, i) =>
                    `${i + 1}. [${task.done ? "x" : " "}] ${task.text}`
                )
                .join("\n") || "Список порожній";
        }

        return "Невідома команда";
    }
}

function run_ui(controller, lines) {
    for (const line of lines) {
        console.log("> " + line);
        console.log(controller.handle(line));
    }
}

// Перевірка
const todo = new TodoList();
const controller = new TodoController(todo);

run_ui(controller, [
    "add Вивчити JavaScript",
    "add Зробити домашнє завдання",
    "done 1",
    "list"
]);

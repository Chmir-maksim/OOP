const Status = Object.freeze({
    TODO: "todo",
    DOING: "doing",
    DONE: "done"
});

const Priority = Object.freeze({
    LOW: 1,
    MEDIUM: 2,
    HIGH: 3
});

class Task {
    constructor(title, priority, status = Status.TODO) {
        this.title = title;
        this.priority = priority;
        this.status = status;
    }

    advance() {
        if (this.status === Status.TODO) {
            this.status = Status.DOING;
        } else if (this.status === Status.DOING) {
            this.status = Status.DONE;
        }
    }
}

function by_status(tasks, status) {
    return tasks.filter(task => task.status === status);
}

function next_task(tasks) {
    let unfinished = tasks.filter(
        task => task.status !== Status.DONE
    );

    unfinished.sort((a, b) => b.priority - a.priority);

    return unfinished[0] || null;
}

let tasks = [
    new Task("Вивчити JavaScript", Priority.HIGH),
    new Task("Зробити домашнє завдання", Priority.MEDIUM),
    new Task("Прочитати книгу", Priority.LOW)
];

tasks[0].advance();

console.log("Усі завдання:", tasks);

console.log("Виконуються:", by_status(tasks, Status.DOING));

console.log("Наступне завдання:", next_task(tasks));

class ChatUser {
    constructor(name) {
        this.name = name;
        this.room = null;
        this.messages = [];
    }

    say(text) {
        if (!this.room) {
            throw new Error("RuntimeError: користувач не в кімнаті");
        }

        this.room.broadcast(this, text);
    }

    receive(sender, text) {
        this.messages.push(`${sender.name}: ${text}`);
    }

    leave() {
        if (this.room) {
            this.room.leave(this);
        }
    }
}

class ChatRoom {
    constructor() {
        this.users = new Set();
    }

    join(user) {
        if (user.room) {
            throw new Error("Користувач уже в кімнаті");
        }

        this.users.add(user);
        user.room = this;
    }

    leave(user) {
        this.users.delete(user);
        user.room = null;
    }

    broadcast(sender, text) {
        if (!this.users.has(sender)) {
            throw new Error("RuntimeError: користувач не в кімнаті");
        }

        for (const user of this.users) {
            if (user !== sender) {
                user.receive(sender, text);
            }
        }
    }
}

// Перевірка
const room = new ChatRoom();

const user1 = new ChatUser("Максим");
const user2 = new ChatUser("Андрій");
const user3 = new ChatUser("Олег");

room.join(user1);
room.join(user2);
room.join(user3);

user1.say("Привіт усім!");

console.log("Андрій:", user2.messages);
console.log("Олег:", user3.messages);

user2.leave();

user1.say("Як справи?");

console.log("Повідомлення Андрія:", user2.messages);
console.log("Повідомлення Олега:", user3.messages);

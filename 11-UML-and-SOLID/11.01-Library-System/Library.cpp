class Book {
    constructor(title) {
        this.title = title;
        this.isAvailable = true;
    }
}

class Reader {
    constructor(name) {
        this.name = name;
    }
}

class Loan {
    constructor(book, reader) {
        this.book = book;
        this.reader = reader;
        this.date = new Date();
    }
}

class Library {
    constructor() {
        this.books = [];
        this.readers = [];
        this.loans = [];
    }

    addBook(book) {
        this.books.push(book);
    }

    registerReader(reader) {
        this.readers.push(reader);
    }

    lend(book, reader) {
        if (!this.books.includes(book)) {
            throw new Error("Книги немає в бібліотеці");
        }

        if (!book.isAvailable) {
            throw new Error("Книга вже видана");
        }

        if (!this.readers.includes(reader)) {
            throw new Error("Читач не зареєстрований");
        }

        book.isAvailable = false;

        const loan = new Loan(book, reader);
        this.loans.push(loan);

        return loan;
    }

    returnBook(book) {
        const loan = this.loans.find(
            item => item.book === book
        );

        if (!loan) {
            throw new Error("Позики не знайдено");
        }

        book.isAvailable = true;

        this.loans.splice(this.loans.indexOf(loan), 1);
    }
}

// Перевірка
const library = new Library();

const book = new Book("JavaScript для початківців");
const reader = new Reader("Максим");

library.addBook(book);
library.registerReader(reader);

library.lend(book, reader);

console.log("Книга видана:", book.title);
console.log("Журнал позик:", library.loans);

library.returnBook(book);

console.log("Книга повернена:", book.isAvailable);

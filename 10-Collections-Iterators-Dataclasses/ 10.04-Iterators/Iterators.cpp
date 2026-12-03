class Fibonacci {
    constructor(n) {
        this.n = n;
        this.a = 0;
        this.b = 1;
        this.count = 0;
    }

    [Symbol.iterator]() {
        return this;
    }

    next() {
        if (this.count >= this.n) {
            return { done: true };
        }

        let value = this.a;

        [this.a, this.b] = [this.b, this.a + this.b];

        this.count++;

        return { value, done: false };
    }
}

class Countdown {
    constructor(n) {
        this.n = n;
    }

    *[Symbol.iterator]() {
        for (let i = this.n; i >= 1; i--) {
            yield i;
        }
    }
}

let fib = new Fibonacci(10);

console.log("Фібоначчі:");

for (let number of fib) {
    console.log(number);
}

console.log("Повторний обхід Fibonacci:");
console.log([...fib]);

let countdown = new Countdown(5);

console.log("Перший обхід:", [...countdown]);
console.log("Другий обхід:", [...countdown]);

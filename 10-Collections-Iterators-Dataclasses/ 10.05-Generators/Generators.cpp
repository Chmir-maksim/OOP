// Розбиття на частини
function* chunks(seq, n) {
    for (let i = 0; i < seq.length; i += n) {
        yield seq.slice(i, i + n);
    }
}

// Вікна
function* windows(seq, k) {
    for (let i = 0; i <= seq.length - k; i++) {
        yield seq.slice(i, i + k);
    }
}

// Отримання перших n елементів
function* take(iterable, n) {
    let count = 0;

    for (let item of iterable) {
        if (count++ >= n) return;
        yield item;
    }
}

// Нескінченний генератор простих чисел
function* primes() {
    let number = 2;

    while (true) {
        let isPrime = true;

        for (let i = 2; i <= Math.sqrt(number); i++) {
            if (number % i === 0) {
                isPrime = false;
                break;
            }
        }

        if (isPrime) yield number;

        number++;
    }
}

let numbers = [1, 2, 3, 4, 5, 6, 7, 8];

console.log("Chunks:", [...chunks(numbers, 3)]);

console.log("Windows:", [...windows(numbers, 3)]);

console.log("Take:", [...take(numbers, 4)]);

console.log("Прості числа:", [...take(primes(), 10)]);

// Перевірка лінивості
let generator = chunks(numbers, 2);

console.log("Генератор створено:", generator);

console.log("Перший елемент:", generator.next());

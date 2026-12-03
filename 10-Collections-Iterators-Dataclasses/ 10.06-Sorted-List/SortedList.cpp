class SortedList {
    constructor() {
        this.data = [];
    }

    add(value) {
        let left = 0;
        let right = this.data.length;

        while (left < right) {
            let mid = Math.floor((left + right) / 2);

            if (this.data[mid] < value) {
                left = mid + 1;
            } else {
                right = mid;
            }
        }

        this.data.splice(left, 0, value);
    }

    remove(value) {
        let index = this.data.indexOf(value);

        if (index === -1) {
            throw new Error("ValueError: елемент відсутній");
        }

        this.data.splice(index, 1);
    }

    contains(value) {
        let left = 0;
        let right = this.data.length - 1;

        while (left <= right) {
            let mid = Math.floor((left + right) / 2);

            if (this.data[mid] === value) return true;

            if (this.data[mid] < value) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }

        return false;
    }

    get length() {
        return this.data.length;
    }

    get(index) {
        return this.data[index];
    }

    [Symbol.iterator]() {
        return this.data[Symbol.iterator]();
    }

    toString() {
        return `SortedList(${this.data.join(", ")})`;
    }
}

let list = new SortedList();

list.add(5);
list.add(2);
list.add(8);
list.add(1);

console.log("Список:", list.toString());

console.log("Є число 5:", list.contains(5));

console.log("Довжина:", list.length);

console.log("Елемент:", list.get(2));

list.remove(5);

console.log("Після видалення:", list.toString());

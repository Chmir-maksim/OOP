class BubbleSort {
    sort(arr) {
        let a = [...arr];
        let comparisons = 0;

        for (let i = 0; i < a.length; i++) {
            for (let j = 0; j < a.length - i - 1; j++) {
                comparisons++;

                if (a[j] > a[j + 1]) {
                    [a[j], a[j + 1]] = [a[j + 1], a[j]];
                }
            }
        }

        return { result: a, comparisons };
    }
}

class InsertionSort {
    sort(arr) {
        let a = [...arr];
        let comparisons = 0;

        for (let i = 1; i < a.length; i++) {
            let key = a[i];
            let j = i - 1;

            while (j >= 0) {
                comparisons++;

                if (a[j] <= key) break;

                a[j + 1] = a[j];
                j--;
            }

            a[j + 1] = key;
        }

        return { result: a, comparisons };
    }
}

class MergeSort {
    sort(arr) {
        let comparisons = 0;

        const merge = (left, right) => {
            let result = [];

            while (left.length && right.length) {
                comparisons++;

                if (left[0] <= right[0]) {
                    result.push(left.shift());
                } else {
                    result.push(right.shift());
                }
            }

            return [...result, ...left, ...right];
        };

        const divide = (a) => {
            if (a.length <= 1) return a;

            const mid = Math.floor(a.length / 2);

            return merge(
                divide(a.slice(0, mid)),
                divide(a.slice(mid))
            );
        };

        return {
            result: divide([...arr]),
            comparisons
        };
    }
}

class Sorter {
    constructor(strategy) {
        this.strategy = strategy;
    }

    setStrategy(strategy) {
        this.strategy = strategy;
    }

    sort(arr) {
        return this.strategy.sort(arr);
    }
}

// Перевірка
const numbers = [8, 3, 5, 1, 9, 2];

const sorter = new Sorter(new BubbleSort());

console.log("Bubble:", sorter.sort(numbers));

sorter.setStrategy(new InsertionSort());
console.log("Insertion:", sorter.sort(numbers));

sorter.setStrategy(new MergeSort());
console.log("Merge:", sorter.sort(numbers));

class Node {
    constructor(value) {
        this.value = value;
        this.left = null;
        this.right = null;
    }
}

class BST {
    constructor() {
        this.root = null;
        this.count = 0;
    }

    insert(value) {
        const addNode = (node) => {
            if (!node) return new Node(value);

            if (value < node.value) {
                node.left = addNode(node.left);
            } else if (value > node.value) {
                node.right = addNode(node.right);
            }

            return node;
        };

        if (!this.has(value)) {
            this.root = addNode(this.root);
            this.count++;
        }
    }

    has(value) {
        let current = this.root;

        while (current) {
            if (current.value === value) return true;

            current = value < current.value
                ? current.left
                : current.right;
        }

        return false;
    }

    get length() {
        return this.count;
    }

    height(node = this.root) {
        if (!node) return 0;

        return 1 + Math.max(
            this.height(node.left),
            this.height(node.right)
        );
    }

    *inOrder(node = this.root) {
        if (!node) return;

        yield* this.inOrder(node.left);
        yield node.value;
        yield* this.inOrder(node.right);
    }

    min() {
        if (!this.root) return null;

        let node = this.root;

        while (node.left) {
            node = node.left;
        }

        return node.value;
    }

    max() {
        if (!this.root) return null;

        let node = this.root;

        while (node.right) {
            node = node.right;
        }

        return node.value;
    }
}

let tree = new BST();

[50, 30, 70, 20, 40, 60, 80].forEach(x => tree.insert(x));

console.log("Дерево:", [...tree.inOrder()]);
console.log("Чи є 40:", tree.has(40));
console.log("Кількість:", tree.length);
console.log("Висота:", tree.height());
console.log("Мінімум:", tree.min());
console.log("Максимум:", tree.max());

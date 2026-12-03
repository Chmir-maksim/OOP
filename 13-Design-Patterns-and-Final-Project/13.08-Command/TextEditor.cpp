class TextEditor {
    constructor(text = "") {
        this.text = text;
    }

    insert(pos, value) {
        this.text =
            this.text.slice(0, pos) +
            value +
            this.text.slice(pos);
    }

    delete(pos, length) {
        const deleted = this.text.slice(pos, pos + length);

        this.text =
            this.text.slice(0, pos) +
            this.text.slice(pos + length);

        return deleted;
    }
}

class InsertCommand {
    constructor(editor, pos, text) {
        this.editor = editor;
        this.pos = pos;
        this.text = text;
    }

    execute() {
        this.editor.insert(this.pos, this.text);
    }

    undo() {
        this.editor.delete(this.pos, this.text.length);
    }
}

class DeleteCommand {
    constructor(editor, pos, length) {
        this.editor = editor;
        this.pos = pos;
        this.length = length;
        this.deleted = "";
    }

    execute() {
        this.deleted = this.editor.delete(
            this.pos,
            this.length
        );
    }

    undo() {
        this.editor.insert(this.pos, this.deleted);
    }
}

class History {
    constructor() {
        this.undoStack = [];
        this.redoStack = [];
    }

    execute(command) {
        command.execute();

        this.undoStack.push(command);
        this.redoStack = [];
    }

    undo() {
        if (!this.undoStack.length) return;

        const command = this.undoStack.pop();

        command.undo();
        this.redoStack.push(command);
    }

    redo() {
        if (!this.redoStack.length) return;

        const command = this.redoStack.pop();

        command.execute();
        this.undoStack.push(command);
    }
}

// Перевірка
const editor = new TextEditor("Привіт");
const history = new History();

history.execute(new InsertCommand(editor, 6, " Максим"));

console.log("Після вставки:", editor.text);

history.undo();
console.log("Після Undo:", editor.text);

history.redo();
console.log("Після Redo:", editor.text);

history.execute(new DeleteCommand(editor, 7, 6));

console.log("Після видалення:", editor.text);

history.undo();
console.log("Після відновлення:", editor.text);

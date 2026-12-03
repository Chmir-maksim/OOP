class ReportData {
    constructor(numbers) {
        this.numbers = numbers;
    }

    sum() {
        return this.numbers.reduce((a, b) => a + b, 0);
    }

    avg() {
        return this.sum() / this.numbers.length;
    }
}

class TextFormatter {
    format(report) {
        return `Сума: ${report.sum()}
Середнє: ${report.avg()}`;
    }
}

class CsvFormatter extends TextFormatter {
    format(report) {
        return `Sum,Average
${report.sum()},${report.avg()}`;
    }
}

class Saver {
    save(text) {
        console.log("Збережено:", text);
    }
}

class MemorySaver extends Saver {
    constructor() {
        super();
        this.content = "";
    }

    save(text) {
        this.content = text;
    }
}

// Тест
const data = new ReportData([10, 20, 30, 40]);

const formatter = new TextFormatter();
const saver = new MemorySaver();

const result = formatter.format(data);

saver.save(result);

console.log(saver.content);

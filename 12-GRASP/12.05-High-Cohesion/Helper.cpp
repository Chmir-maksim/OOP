class Stats {
    average(numbers) {
        return numbers.reduce((a, b) => a + b, 0) / numbers.length;
    }

    median(numbers) {
        const sorted = [...numbers].sort((a, b) => a - b);
        const mid = Math.floor(sorted.length / 2);

        if (sorted.length % 2 === 0) {
            return (sorted[mid - 1] + sorted[mid]) / 2;
        }

        return sorted[mid];
    }
}

class TextTools {
    slugify(text) {
        return text
            .toLowerCase()
            .trim()
            .replace(/\s+/g, "-")
            .replace(/[^\p{L}\p{N}-]/gu, "");
    }

    wordCount(text) {
        return text.trim()
            ? text.trim().split(/\s+/).length
            : 0;
    }
}

class Calendar {
    isLeapYear(year) {
        return year % 400 === 0 ||
            (year % 4 === 0 && year % 100 !== 0);
    }

    daysInMonth(month, year) {
        return new Date(year, month, 0).getDate();
    }
}

// Перевірка
const stats = new Stats();
const textTools = new TextTools();
const calendar = new Calendar();

console.log("Середнє:", stats.average([10, 20, 30]));
console.log("Медіана:", stats.median([5, 2, 8, 1, 4]));

console.log("Slug:", textTools.slugify("Hello World!"));
console.log("Кількість слів:", textTools.wordCount("Привіт світ JavaScript"));

console.log("Високосний рік:", calendar.isLeapYear(2024));
console.log("Днів у місяці:", calendar.daysInMonth(2, 2024));

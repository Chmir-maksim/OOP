class Student {
    constructor(name) {
        this.name = name;
    }
}

class Enrollment {
    constructor(student) {
        this.student = student;
    }
}

class Course {
    constructor(title, capacity) {
        this.title = title;
        this.capacity = capacity;
        this.enrollments = [];
    }

    enroll(student) {
        if (this.enrollments.some(
            e => e.student === student
        )) {
            throw new Error("ValueError: студент уже записаний");
        }

        if (this.enrollments.length >= this.capacity) {
            throw new Error("ValueError: курс переповнений");
        }

        const enrollment = new Enrollment(student);
        this.enrollments.push(enrollment);

        return enrollment;
    }

    students() {
        return Object.freeze(
            this.enrollments.map(e => e.student)
        );
    }
}

// Перевірка
const course = new Course("JavaScript", 2);

const s1 = new Student("Максим");
const s2 = new Student("Андрій");

course.enroll(s1);
course.enroll(s2);

console.log("Студенти:", course.students());

try {
    course.enroll(s1);
} catch (error) {
    console.log(error.message);
}

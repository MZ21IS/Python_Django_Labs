var groupmates = [
    { name: "Максим", surname: "Жиделев", group: "21 ИС", marks: [5, 4, 5] },
    { name: "Александр", surname: "Иванов", group: "21 ИС", marks: [4, 4, 3] },
    { name: "Дмитрий", surname: "Петров", group: "21 ИС", marks: [5, 5, 4] },
    { name: "Андрей", surname: "Смирнов", group: "22 ИС", marks: [3, 4, 3] },
    { name: "Кирилл", surname: "Соколов", group: "22 ИС", marks: [4, 5, 5] },
    { name: "Егор", surname: "Кузнецов", group: "21 ИС", marks: [3, 3, 4] }
];

var rpad = function(str, length) {
    str = str.toString();
    while (str.length < length) {
        str = str + ' ';
    }
    return str;
};

var printStudents = function(students) {
    console.log(
        rpad("Имя", 15),
        rpad("Фамилия", 15),
        rpad("Группа", 10),
        rpad("Оценки", 15),
        "Средний балл"
    );
    console.log("-".repeat(75));

    for (var i = 0; i < students.length; i++) {
        var avg = 0;
        for (var j = 0; j < students[i].marks.length; j++) {
            avg += students[i].marks[j];
        }
        avg = avg / students[i].marks.length;

        console.log(
            rpad(students[i].name, 15),
            rpad(students[i].surname, 15),
            rpad(students[i].group, 10),
            rpad(students[i].marks.join(", "), 15),
            avg.toFixed(2)
        );
    }
    console.log("\n");
};

function filterByGroup(group) {
    var res = [];
    for (var i = 0; i < groupmates.length; i++) {
        if (groupmates[i].group.toLowerCase() === group.toLowerCase()) {
            res.push(groupmates[i]);
        }
    }
    return res;
}

function filterByAverage(minAvg) {
    var res = [];
    for (var i = 0; i < groupmates.length; i++) {
        var avg = 0;
        for (var j = 0; j < groupmates[i].marks.length; j++) {
            avg += groupmates[i].marks[j];
        }
        avg = avg / groupmates[i].marks.length;

        if (avg > minAvg) {
            res.push(groupmates[i]);
        }
    }
    return res;
}

printStudents(groupmates);

var group = prompt("Введите группу для фильтрации:");
if (group !== null && group.trim() !== "") {
    console.log("Студенты группы " + group + ":");
    printStudents(filterByGroup(group.trim()));
}

var avgInput = prompt("Введите минимальный средний балл:");
if (avgInput !== null && avgInput.trim() !== "" && !isNaN(avgInput)) {
    console.log("Студенты со средним баллом выше " + avgInput + ":");
    printStudents(filterByAverage(Number(avgInput)));
}
// 2.
// =========================================================
//             MATRIX ANALYSIS SYSTEM
// =========================================================
// A research laboratory stores experimental data in matrix form.
// Scientists want a program that can analyze the matrix and provide
// different statistics through a menu-driven application.

// The application should allow the user to:

// 1. Count Prime Numbers Row-wise
// 2. Count Perfect Numbers Column-wise
// 3. Display Row-wise Sum
// 4. Exit

// ---------------------------------------------------------
// Requirements
// ---------------------------------------------------------
// 1. Display the following menu repeatedly until the user selects Exit.
//    1. Count Prime Numbers Row-wise
//    2. Count Perfect Numbers Column-wise
//    3. Display Row-wise Sum
//    4. Exit
// 2. Read the number of rows and columns from the user.
// 3. Read all matrix elements from the user.
// 4. Based on the user's choice:
//    Choice 1 - Count Prime Numbers Row-wise
//    ---------------------------------------
//    Count and display the number of prime numbers present
//    in each row of the matrix.
// 5. Choice 2 - Count Perfect Numbers Column-wise
//    --------------------------------------------
//    Count and display the number of perfect numbers present
//    in each column of the matrix.
//    Note:
//    A perfect number is a number that is equal to the sum
//    of its proper divisors.
//    Examples:
//    6  = 1 + 2 + 3
//    28 = 1 + 2 + 4 + 7 + 14
// 6. Choice 3 - Display Row-wise Sum
//    --------------------------------
//    Calculate and display the sum of each row.
// 7. Choice 4 - Exit
//    --------------------------------
//    Display:
//    "Thank You for Using Matrix Analysis System"
// ---------------------------------------------------------
// Sample Input/Output
// ---------------------------------------------------------
// Menu
// 1. Count Prime Numbers Row-wise
// 2. Count Perfect Numbers Column-wise
// 3. Display Row-wise Sum
// 4. Exit

// Enter your choice: 1

// Enter rows: 3
// Enter columns: 3

// Enter matrix elements:
// 2 4 5
// 6 7 8
// 11 28 13

// Output:
// Row 1 Prime Count = 2
// Row 2 Prime Count = 1
// Row 3 Prime Count = 2

// ---------------------------------------------------------

// Menu
// 1. Count Prime Numbers Row-wise
// 2. Count Perfect Numbers Column-wise
// 3. Display Row-wise Sum
// 4. Exit

// Enter your choice: 2

// Output:
// Column 1 Perfect Number Count = 1
// Column 2 Perfect Number Count = 1
// Column 3 Perfect Number Count = 0

// ---------------------------------------------------------

// Menu
// 1. Count Prime Numbers Row-wise
// 2. Count Perfect Numbers Column-wise
// 3. Display Row-wise Sum
// 4. Exit

// Enter your choice: 3

// Output:
// Row 1 Sum = 11
// Row 2 Sum = 21
// Row 3 Sum = 52

// ---------------------------------------------------------

// Menu
// 1. Count Prime Numbers Row-wise
// 2. Count Perfect Numbers Column-wise
// 3. Display Row-wise Sum
// 4. Exit

// Enter your choice: 4

// Output:
// Thank You for Using Matrix Analysis System

// =========================================================


let choice;

do {
    console.log("MATRIX ANALYSIS SYSTEM");

    console.log(`Menu
1. Count Prime Numbers Row-wise
2. Count Perfect Numbers Column-wise
3. Display Row-wise Sum
4. Exit`);

    choice = Number(prompt("Enter your choice:"));

    if (choice >= 1 && choice <= 3) {

        let row = Number(prompt("Enter number of rows:"));
        let col = Number(prompt("Enter number of columns:"));

        let matrix = [];

        console.log("Enter Matrix Elements:");

        for (let i = 0; i < row; i++) {
            let temp = [];

            for (let j = 0; j < col; j++) {
                temp.push(Number(prompt(`Enter element [${i}][${j}]:`)));
            }

            matrix.push(temp);
        }

        switch (choice) {

            case 1:
                // Prime Numbers Row-wise

                for (let i = 0; i < row; i++) {
                    let res = 0;

                    for (let j = 0; j < col; j++) {
                        let num = matrix[i][j];
                        let prime = true;

                        if (num <= 1) {
                            prime = false;
                        } else {
                            for (let k = 2; k <= Math.sqrt(num); k++) {
                                if (num % k === 0) {
                                    prime = false;
                                    break;
                                }
                            }
                        }

                        if (prime) {
                            res++;
                        }
                    }

                    console.log(`Row ${i + 1} Prime Count = ${res}`);
                }
                break;

            case 2:
                for (let j = 0; j < col; j++) {
                    let res = 0;

                    for (let i = 0; i < row; i++) {
                        let num = matrix[i][j];
                        let sum = 0;

                        for (let k = 1; k <= Math.floor(num / 2); k++) {
                            if (num % k === 0) {
                                sum += k;
                            }
                        }

                        if (num > 1 && sum === num) {
                            res++;
                        }
                    }

                    console.log(`Column ${j + 1} Perfect Number Count = ${res}`);
                }
                break;

            case 3:
                // Row-wise Sum

                for (let i = 0; i < row; i++) {
                    let sum = 0;

                    for (let j = 0; j < col; j++) {
                        sum += matrix[i][j];
                    }

                    console.log(`Row ${i + 1} Sum = ${sum}`);
                }
                break;
        }

    } else if (choice === 4) {
        console.log("Thank You for Using Matrix Analysis System");

    } else {
        console.log("Invalid Choice");
    }

} while (choice !== 4);

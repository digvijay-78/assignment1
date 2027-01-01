// 1.
// =========================================================
//         MATRIX OPERATIONS MANAGEMENT SYSTEM
// =========================================================


// A data analysis company stores numerical information in matrix form.
// To help employees perform matrix-related operations efficiently,
// the company wants a menu-driven application.

// The application should allow the user to:

// 1. Add Two Matrices
// 2. Subtract Two Matrices
// 3. Compare Two Matrices
// 4. Exit

// The user must enter the number of rows, columns, and all matrix
// elements. The program should perform the selected operation and
// display the result.

// ---------------------------------------------------------
// Requirements
// ---------------------------------------------------------

// 1. Display the following menu repeatedly until the user chooses Exit.

//    1. Add Two Matrices
//    2. Subtract Two Matrices
//    3. Compare Two Matrices
//    4. Exit

// 2. Read the number of rows and columns from the user.

// 3. Read all elements of Matrix A and Matrix B from the user whenever
//    required.

// 4. Based on the user's choice:

//    Choice 1 - Add Two Matrices
//    --------------------------------
//    Add corresponding elements of both matrices and display
//    the resultant matrix.

// 5. Choice 2 - Subtract Two Matrices
//    --------------------------------
//    Subtract corresponding elements of Matrix B from Matrix A
//    and display the resultant matrix.

// 6. Choice 3 - Compare Two Matrices
//    --------------------------------
//    Check whether both matrices are equal.

//    Two matrices are considered equal if:
//    - They have the same dimensions.
//    - Corresponding elements are equal.

//    Display:
//    "Matrices are Equal"
//    or
//    "Matrices are Not Equal"

// 7. Choice 4 - Exit
//    --------------------------------
//    Display:
//    "Thank You for Using Matrix Operations Management System"

// ---------------------------------------------------------
// Sample Input/Output
// ---------------------------------------------------------

// Menu
// 1. Add Two Matrices
// 2. Subtract Two Matrices
// 3. Compare Two Matrices
// 4. Exit

// Enter your choice: 1

// Enter number of rows: 2
// Enter number of columns: 2

// Enter Matrix A:
// 1 2
// 3 4

// Enter Matrix B:
// 5 6
// 7 8

// Result Matrix:
// 6 8
// 10 12

// ---------------------------------------------------------

// Menu
// 1. Add Two Matrices
// 2. Subtract Two Matrices
// 3. Compare Two Matrices
// 4. Exit

// Enter your choice: 3

// Enter number of rows: 2
// Enter number of columns: 2

// Enter Matrix A:
// 1 2
// 3 4

// Enter Matrix B:
// 1 2
// 3 4

// Output:
// Matrices are Equal

// ---------------------------------------------------------

// Menu
// 1. Add Two Matrices
// 2. Subtract Two Matrices
// 3. Compare Two Matrices
// 4. Exit

// Enter your choice: 4

// Output:
// Thank You for Using Matrix Operations Management System

// =========================================================

console.log("Matrix Operations Management System")
console.log(` Menu
1. Add Two Matrices
2. Subtract Two Matrices
3. Compare Two Matrices
4. Exit`)

let a = Number(prompt("Enter your choice:"));

switch(a){
    case 1:
        console.log("Add Two Matrices")
        let row=Number(prompt("Enter number of rows: "))
        let col=Number(prompt("Enter number of columns: "))
        let matrixA=[]

        console.log("Enter Matrix A:")
        for(let i=0;i<row;i++){
            let temp=[]
            for (let j=0;j<col;j++){
                temp.push(Number(prompt(`Enter the ${i}${j} element`)))
            }
            matrixA.push(temp)       
        }
        let matrixB=[]
        console.log("Enter Matrix B:")
        for(let i=0;i<row;i++){
            let temp=[]
            for (let j=0;j<col;j++){
                temp.push(Number(prompt(`Enter the ${i}${j} element`)))
            }
            matrixB.push(temp)
        }
        let res=[]
        for (let i = 0;i<row;i++) {
            let temp=[]
            for (let j = 0;j<col;j++) {
                  temp.push(matrixA[i][j]+matrixB[i][j])
            }
            res.push(temp)
        }
        console.log("Matrix A:", matrixA);
        console.log("Matrix B:", matrixB);
        console.log("Result Matrix:")

        console.log(res)

        break;
    case 2:

        console.log("Subtract Two Matrices")
        let row1=Number(prompt("Enter number of rows: "))
        let col1=Number(prompt("Enter number of columns: "))
        let matrixA1=[]

        console.log("Enter Matrix A:")
        for(let i=0;i<row1;i++){
            let temp=[]
            for (let j=0;j<col1;j++){
                temp.push(Number(prompt(`Enter the ${i}${j} element`)))
            }
            matrixA1.push(temp)       
        }
        let matrixB1=[]
        console.log("Enter Matrix B:")
        for(let i=0;i<row1;i++){
            let temp=[]
            for (let j=0;j<col1;j++){
                temp.push(Number(prompt(`Enter the ${i}${j} element`)))
            }
            matrixB1.push(temp)
        }
        let res1=[]
        for (let i = 0;i<row1;i++) {
            let temp=[]
            for (let j = 0;j<col1;j++) {
                  temp.push(matrixA1[i][j]-matrixB1[i][j])
            }
            res1.push(temp)
        }
        console.log("Matrix A:", matrixA1);
        console.log("Matrix B:", matrixB1);
        console.log("Result Matrix:")

        console.log(res1)

        break;
    case 3:
        console.log("Compare Two Matrices")
        let row2=Number(prompt("Enter number of rows: "))
        let col2=Number(prompt("Enter number of columns: "))
        let matrixA2=[]

        console.log("Enter Matrix A:")
        for(let i=0;i<row2;i++){
            let temp=[]
            for (let j=0;j<col2;j++){
                temp.push(Number(prompt(`Enter the ${i}${j} element`)))
            }
            matrixA2.push(temp)       
        }
        let matrixB2=[]
        console.log("Enter Matrix B:")
        for(let i=0;i<row2;i++){
            let temp=[]
            for (let j=0;j<col2;j++){
                temp.push(Number(prompt(`Enter the ${i}${j} element`)))
            }
            matrixB2.push(temp)
        }

        let res2=false
         for (let i = 0;i<row2;i++) {
            let temp=false
            for (let j = 0;j<col2;j++) {
                if (matrixA2[i][j]!==matrixB2[i][j]){
                    temp=true
                    break
                }
         }
         if (temp){
            res2=true
            break
         }
        }
        if (res2){
            console.log("Matrices are not equal");
            
        }
        else{
            console.log("Matrices are Equal")
        }
        break;
    case 4:
        console.log("Thank You for Using Matrix Operations Management System");
        break;
    default:
        console.log("Invalid choice");
}



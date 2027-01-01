// NOTE: in all the programs read length and array elements from user
// =====================================================================
// 1.Student Marks Management
// Create a program to store student marks in a List and perform operations.
// Requirements:
// Add student marks into a List
// Display all marks
// Find highest and lowest marks
// Count students who scored above 75
// Test Cases:

// Input: [45, 67, 89, 90, 76] → Highest = 90, Lowest = 45, Count Above 75 = 3
// Input: [10, 20, 30] → Highest = 30, Lowest = 10, Count Above 75 = 0
// Input: [100, 99, 98] → Highest = 100, Lowest = 98, Count Above 75 = 3

let a1=prompt("enter the number").split(" ").map(Number)
let h1=a1[0]
let l1=a1[0]
let c1=0
for (e of a1){
    if (e>75){
        c1++
    }
    if (e>h1){
        h1=e
    }
    if (e<l1){
        l1=e
    }
}
console.log(a1,"→ Highest =",h1,", Lowest =",l1,", Count Above 75 = ",c1)
// 2.Employee Salary Processing
// Store employee salaries in a List and calculate details.

// Requirements:

// Store salaries
// Find average salary
// Display salaries greater than average
// Remove salaries below 15000

// Test Cases:

// Input: [10000, 20000, 30000] → Average = 20000, Above Average = 30000
// Input: [15000, 15000, 15000] → Average = 15000
// Input: [5000, 7000] → Remaining List = []
let a2=prompt("enter the number").split(" ").map(Number)
let avg2=0
let sum2=0
let above2=[]
for (e of a2){
     sum2+=e
}
avg2=sum2/a2.length
for(let i=0;i<a2.length;i++){
    if(a2[i]>avg2){
        above2.push(a2[i])
    }
}

for(let i=a2.length-1;i>=0;i--){
    if(a2[i]<15000){
        a2.splice(i,1)
    }
}

console.log("Average =",avg2)
console.log("Above Average =",above2)
console.log("Remaining List =",a2)

// 3.
// # Assignment: Prime Number Analyzer using List (Python)
// ## Scenario
// A coaching institute stores student lucky numbers in a Python List.
// Your task is to analyze the list and identify prime numbers for a scholarship selection process.
// You must iterate through every element of the list and perform prime number analysis.
// ---
// # Requirements
// Write a Python program to:
// 1. Store integer values in a List
// 2. Iterate through all elements of the List
// 3. Check whether each number is prime or not
// 4. Display all prime numbers
// 5. Count total prime numbers
// 6. Count total non-prime numbers
// 7. Find the largest prime number from the List
// 8. Store all prime numbers into another List
// 9. Sort the prime numbers in ascending order and display them
// ---
// # Test Case 1
// ## Input
// [2, 3, 4, 5, 6, 7, 8]
// ## Expected Output
// Prime Numbers: 2 3 5 7
// Prime Count: 4
// Non-Prime Count: 3
// Largest Prime Number: 7
// Prime List: [2, 3, 5, 7]
// Sorted Prime List: [2, 3, 5, 7]
// ---

// # Test Case 2
// ## Input
// [10, 11, 12, 13, 14, 15]
// ## Expected Output
// Prime Numbers: 11 13
// Prime Count: 2
// Non-Prime Count: 4
// Largest Prime Number: 13
// Prime List: [11, 13]
// Sorted Prime List: [11, 13]
// ---
// # Test Case 3
// ## Input
// [1, 2, 17, 19, 20, 25]
// ## Expected Output
// Prime Numbers: 2 17 19
// Prime Count: 3
// Non-Prime Count: 3
// Largest Prime Number: 19
// Prime List: [2, 17, 19]
// Sorted Prime List: [2, 17, 19]
// ---
// # Test Case 4
// ## Input
// [4, 6, 8, 9, 10]
// ## Expected Output

// Prime Numbers: None
// Prime Count: 0
// Non-Prime Count: 5
// Largest Prime Number: Not Available
// Prime List: []
// Sorted Prime List: []

// ---

// # Test Case 5

// ## Input

// [29, 31, 37, 41]

// ## Expected Output

// Prime Numbers: 29 31 37 41
// Prime Count: 4
// Non-Prime Count: 0
// Largest Prime Number: 41
// Prime List: [29, 31, 37, 41]
// Sorted Prime List: [29, 31, 37, 41]

// ---

let a3=prompt("enter the list").split(" ").map(Number)
let p3=""
let pc3=0
let n3=0
let l3=0
let pl3=[]
let sl3=[]
for (e of a3){
    let temp=0
    if (e<2){
    n3++
    continue
        }
    for (let i=2;i<e**0.5;i++){
        if (e%i===0){
            n3++
            temp=1
            break
        }
    }

    if (temp===0){
        pc3++
        p3+=e+" "
        pl3.push(e)
        if (e>l3){
            l3=e
        }
    }
}
console.log("")

// 4.
// Palindrome Number List Checker
// Scenario

// A system checks lucky numbers which are palindromes.

// Requirements
// Check palindrome numbers
// Store palindrome numbers in list
// Count palindrome numbers
// Find largest palindrome
// Sort palindrome list
// Test Cases

// Input:
// [121, 131, 20, 44, 55, 100]

// Output:

// Palindromes: [121, 131, 44, 55]
// Count: 4
// Largest: 131
// Sorted: [44, 55, 121, 131]

let a4=prompt("enter the no").split(" ").map(Number)
let p4=[]
let pc4=0
let l4=a4[0]
let sorted4=[]
for (e of a4){
    let temp=""
    for (let i=a4.length;i>0;i--){
        temp+=String(e[i])
    }
    if (Number(temp)===e){
        pc4++
        p4.push(e)
        if (e>l4){
            l4=e
        }
    }
}
sorted4.sort()
console.log(p4)
console.log(pc4)
console.log(l4)
console.log(sorted4)


// 5.
//  Student Grade Classification System (Python List Assignment)
// A school stores student marks in a list. The system must analyze the marks and generate a *clear performance report*
// by grouping students into grade categories.

// Write a Python program to:

// * Iterate through the list of marks
// * Assign grades based on marks:

//   * *>= 90 → A*
//   * *>= 75 and < 90 → B*
//   * *>= 50 and < 75 → C*
//   * *< 50 → Fail*
// * Store each category in separate lists
// * Count students in each category
// * Display a *final structured report (important)*
// ---
// ## 📌 Output Format (Mandatory)
// Your output must be displayed exactly in this format:
// ===== STUDENT GRADE REPORT =====
// A Grade Students   : [list]
// B Grade Students   : [list]
// C Grade Students   : [list]
// Fail Students      : [list]

// --------------------------------
// A Count   : X
// B Count   : X
// C Count   : X
// Fail Count: X
// --------------------------------

// Total Students: X


// ---

//  Input

// [95, 82, 67, 45, 30]

// Output


// ===== STUDENT GRADE REPORT =====

// A Grade Students   : [95]
// B Grade Students   : [82]
// C Grade Students   : [67]
// Fail Students      : [45, 30]

// --------------------------------
// A Count   : 1
// B Count   : 1
// C Count   : 1
// Fail Count: 2
// --------------------------------

// Total Students: 5
let a5=prompt("enter the list").split(" ").map(Number)
let grade_a=[]
let grade_b=[]
let grade_c=[]
let failed=[]
let ac=0
let bc=0
let cc=0
let failc=0
for (e of a5){
    if (e>=90){
        grade_a.push(e)
        ac++
    }
    else if (e>=75 && e<90){
        grade_b.push(e)
        bc++
    }
    else if (e>= 50 && e<75 ){
        grade_c.push(e)
        cc++
    }
    else{
        failed.push(e)
        failc++
    }
}
console.log("===== STUDENT GRADE REPORT =====")
console.log(" A Grade Students   : ",grade_a)
console.log(" B Grade Students   : ",grade_b)
console.log(" C Grade Students   : ",grade_c)
console.log("Fail Students      :",failed)
console.log("--------------------------------")
console.log("A Count   : ",ac)
console.log("B Count   : ",bc)
console.log("C Count   : ",cc)
console.log("Fail Count: ",failc)
console.log("--------------------------------")


// 6.
//  Frequency Count of Elements (Advanced Scenario-Based Problem)
// A government survey department collects responses from different regions. Each response is stored as an 
// integer in a list (representing selected option IDs).
// The department wants to analyze:
// * How many times each option was selected
// * Most popular option
// * Least popular option
// * Detect invalid entries (negative numbers or zeros)
// ---
//  Requirements
// Write a Python program to:
// 1. Store survey responses in a list
// 2. Ignore invalid entries (≤ 0)
// 3. Count frequency of each valid number
// 4. Display frequency in sorted order
// 5. Find the most frequently selected option
// 6. Find the least frequently selected option (excluding invalid data)
// 7. Store frequency in a dictionary
// ---
// NOTE:
// * Avoid using built-in `Counter`
// ## Input Format
// A list of integers representing responses.
// ---
// # Scenario 1: Normal Survey Data
// ## Input
// [1, 2, 2, 3, 3, 3, 4, 1, 2]
// ## Output
// Frequency Count:
// 1 → 2
// 2 → 3
// 3 → 3
// 4 → 1
// Most Frequent: 2 or 3 (tie)
// Least Frequent: 4
// ---
// # Scenario 2: Data with Invalid Entries
// ## Input

// [1, 2, -1, 3, 0, 2, 4, -5, 3, 3]

// ## Output


// Invalid Entries Ignored: [-1, 0, -5]

// Frequency Count:
// 1 → 1
// 2 → 2
// 3 → 3
// 4 → 1

// Most Frequent: 3
// Least Frequent: 1 or 4


// ---

// # Scenario 3: Highly Skewed Data

// ## Input

// [5, 5, 5, 5, 2, 2, 1]

// ## Output


// Frequency Count:
// 1 → 1
// 2 → 2
// 5 → 4

// Most Frequent: 5
// Least Frequent: 1


// ---

// # Scenario 4: All Same Values

// ## Input

// [7, 7, 7, 7, 7]

// ## Output


// Frequency Count:
// 7 → 5

// Most Frequent: 7
// Least Frequent: 7


// ---

// # Scenario 5: Empty / Invalid Only Data

// ## Input

// [-1, 0, -3]

// ## Output


// No valid data found
// ```

// --

let a6=prompt("enter the list").split(" ").map(Number)

let valid={}
let invalid=[]
let most=a6[0]
let least=a6[0]
for (e of a6){
    if (e<=0){
        invalid.push(e)
    }
    else{
        valid[e]+=1
    }
}
valid.sort()
for (i,k of valid){
    if (valid[i[k]]>most[k]){
        most=valid[i]
    }
    if (valid[i[k]]<least[k]){
        least=valid[i]
    }
}


if (invalid.length>0){
    console.log("Invalid Entries Ignored: ",invalid)
}
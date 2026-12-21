// 1.Digit Product Analyzer System
// A data analytics company studies patterns in numeric transaction IDs to detect hidden behaviors.
// For every entered number, the system analyzes relationships between its digits.
// Write a program to:
// Find the product of every pair of adjacent digits
// Display all the products
// Find the sum of all these products
// Find the smallest product value
// If the sum of products is divisible by the total number of digits, print Stable Number
// Otherwise print Unstable Number
// Use loops wherever required.
// Input:
// 57294
// Output:
// Products: 35 14 18 36
// Sum = 103
// Smallest = 14
// Unstable Number

let a1=prompt("enter")
let product1=""
let sum1=0
let smallest1=10000000
for (let i=1;i<=a1.length-1;i++){
    let v=Number(a1[i-1])*Number(a1[i])
    product1+=v + " "
    sum1+=v
    if (v<smallest1){
        smallest1=v
    } 
}
console.log("Products: ",product1)
console.log("Sum = ",sum1)
console.log("Smallest = ",smallest1)
if (sum1%a1.length==0){
    console.log("Stable Number")
}
else{
    console.log("Unstable Number")
}
// 2.
// Digit Order Break Analyzer
// A number validation system checks whether digits of an ID follow a strict increasing pattern.
//  The moment the pattern breaks, the system stops further checking.
// Write a program to:
// Traverse the digits from left to right
// Check whether each digit is greater than the previous digit
// If the pattern breaks at any point, stop checking further using break
// Display the position where the order breaks (1-based index)
// If no break occurs, print Strictly Increasing Number
// Use loops and break wherever required.
// Input:
// 12357
// Output:
// Strictly Increasing Number
// Input:
// 12342
// Output:
// Break at position = 4
// Not Increasing Number
let a2=prompt("enter")
let res2=0
for (let i=1;i<=a2.length-1;i++){
    if (a2[i]<a2[i-1]){
        console.log("Break at position = ",i+1)
        console.log("Not Increasing Number")
        res2=1
        break
    }
}
if (res2===0){
    console.log("Strictly Increasing Number")
}



// 3.
// Zero Detection & Early Termination System
// A financial system scans transaction IDs digit by digit. If a digit '0' is found, the system immediately 
// stops processing further digits for security reasons.
// Write a program to:
// Traverse each digit of the number from right to left
// Display each digit processed before encountering 0
// Stop the loop immediately when 0 is found using break
// Count how many digits were processed before termination
// If no zero is found, print No Zero Found
// Use loops and break wherever required.
// Input:
// 572049
// Output:
// Digits Processed: 9 4
// Count = 2
// Zero Found - Process Stopped
// Input:
// 56789
// Output:
// Digits Processed: 9 8 7 6 5
// Count = 5
// No Zero Found

let a3=prompt("enter")
let res3=0
let digit3=""
for (let i=a3.length-1;i>=0;i--){
    if (Number(a3[i]!=0)){
        digit3+= a3[i]+" "
        res3+=1
    }
    else{
        break
    }
}
console.log("Digits Processed: ",digit3.trim())
console.log("Count = ",res3);
if (res3==a3.length){
    console.log("No Zero Found")
}
else{
    console.log("Zero Found - Process Stopped");
    
}
// 4.
// 1. Digit Gap Consistency Checker
// A number analysis system checks whether the gap between digits follows a consistent pattern.
// Write a program to:
// Find the absolute difference between first two digits
// Compare this difference with all next adjacent digit differences
// If any difference is not equal to the first difference, stop using break
// Display:
// - Initial gap
// - Whether all gaps are same or not
// Input:
// 8642
// Output:
// Initial Gap = 2
// Consistent Pattern
// Input:
// 97531
// Output:
// Initial Gap = 2
// Consistent Pattern
// Input:
// 5321
// Output:
// Initial Gap = 2
// Pattern Break Detected

let a4=prompt("enter")
let res4=Math.abs(Number(a4[0])-Number(a4[1]))
let c4=0
console.log("Initial Gap = ",res4)
for (let i=1;i<=a4.length-2;i++){
    if (Math.abs(Number(a4[i])-Number(a4[i+1]))!==res4){
        console.log("Pattern Break Detected")
        c4=1
        break
    }
}
if (c4===0){
    console.log(" Consistent Pattern")
}

// 5. Digit Alternating Sum System
// A coding system calculates alternating sum of digits (add, subtract, add...).
// Write a program to:
// Traverse digits from left to right
// Add first digit, subtract second, add third, and so on
// Display final alternating sum
// If result is positive → print Positive Pattern
// Else → print Negative Pattern
// Input:
// 1234
// Output:
// Result = -2
// Negative Pattern
// Input:
// 8642
// Output:
// Result = 8
// Positive Pattern


let a5=prompt("enter")
let res5=0
for (let i=0;i<=a5.length;i++){
    if (i%2==0){
        res5+=Number(a5[i])
    }
    else{
        res5-=Number(a5[i])
    }
}
console.log("Result = ",res5)
if (res5<0){
    console.log("Negative Pattern")
}
else{
    console.log("Postive Pattern")
}

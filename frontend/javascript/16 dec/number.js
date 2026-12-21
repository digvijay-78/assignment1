// 1. Adjacent Digit Difference Analyzer
// A system analyzes differences between consecutive digits in a number.
// Write a program to:
// Find the difference between every pair of adjacent digits
// Display all differences
// Count how many differences are even
// Find the largest difference
// If all differences are same → print Uniform Difference
// Else → print Non-Uniform Pattern
// Input:
// 84261
// Output:
// Differences: 4 2 4 5
// Even Differences Count = 3
// Max Difference = 5
// Non-Uniform Pattern
let a1=Number(prompt("enter"))
let ad=""
let ed=0
let md=0
let t=0
let prev= -1
while (a1>=10){
    let l=a1%10
    let lsecond=Math.floor(a1/10)%10
    let diff=Math.abs(l-lsecond)
    if (diff>md){
        md=diff
    }
    ad+=String(diff)+" "
    if (diff%2==0){
        ed+=1
    }
     if (prev != -1 && prev != diff) {
        t = 1
    }
    prev=diff
    a1=Math.floor(a1/10)
}
console.log("Differences:",ad.trim())
console.log("Even Differences Count = ",ed)
console.log("Max Difference = ",md)
if (t==0){
    console.log("Uniform Pattern")
}
else{
    console.log("Non-Uniform Pattern")
}



// 2. Digit Sum Mirror Checker

// A validation system checks symmetry in digit sums.

// Write a program to:

// Split number into two halves
// Find sum of first half digits
// Find sum of second half digits
// Display both sums
// If both sums are equal → print Balanced Number
// Else → print Unbalanced Number
// Input:
// 123321
// Output:
// First Half Sum = 6
// Second Half Sum = 6
// Balanced Number

a2=prompt("enter")
f2=0
l2=0
let mid=Math.floor(a2.length/2)
for (let i=0;i<a2.length;i++)
    {
    
    if (i<mid){
        f2+=Number(a2[i])
    }
    else{
        l2+=Number(a2[i])
    }
}
console.log("First Half Sum = ",f2)
console.log("Second Half Sum = ",l2)
if (f2==l2){
    console.log("Balanced Number")
}
else{
    console.log("Unbalanced")
}

// 3.
// Digit Neighbor Sum Analyzer

// A system analyzes the relationship between a digit and its immediate neighbors.

// Write a program to:

// Traverse digits from left to right (ignore first and last digit)
// For each digit, calculate sum of its adjacent digits
// Check if current digit is equal to the sum of its neighbors
// Display such digits
// Count how many such digits exist
// If none found → print No Matching Digit
// Else → print Neighbor Sum Pattern Found

// Input:
// 121314

// Output:
// Matching Digits: 2 3
// Count = 2
// Neighbor Sum Pattern Found
let a3=prompt("enter")
let m3=""
let c3=0
for (let i=0;i<a3.length;i++){
    if (i!=0 && i!=a3.length-1){
        let c=Number(a3[i-1])+Number(a3[i+1])
        if (c==Number(a3[i])){
            c3+=1
            m3+=a3[i]+" "
        }
    }
}
console.log("Matching Digits: ",m3.trim())
console.log("Count = ",c3)
if (c3!=0){
    console.log("Neighbor Sum Pattern Found")
}
else{
 console.log("Neighbor Sum Pattern Not Found")   
}


// 4.Digit Gap Analyzer
// A system analyzes the gap between consecutive digits.
// Write a program to:
// Traverse digits from left to right
// Find the absolute difference between current digit and next digit
// Display each difference
// Count how many differences are greater than 2
// Find the maximum difference
// If all differences ≤ 2 → print Smooth Number
// Else → print Irregular Pattern
// Input:
// 86421
// Output:
// Differences: 2 2 2 1
// Count (>2) = 0
// Max Difference = 2
// Smooth Number
let a4=prompt("enter")
let d4=""
let c4=0
let max4=0
for (let i=0;i<a4.length;i++){
    if(i!=a4.length-1){
        let m= Math.abs(Number(a4[i])-Number(a4[i+1]))
        d4+=m +" "
        if (m>2){
            c4+=1
        }
        if (m>max4){
            max4=m
        }
    }
}
console.log("Differences: ",d4)
console.log("Count (>2) = ",c4)
console.log("Max Difference = ",max4)
if (c4==0){
    console.log("Smooth Number")
}
else{
    console.log("Not a Smooth Number")
}



// 5.
// Tech Number Checker
// A number is called a Tech Number if:
// It has even number of digits
// Split it into two equal halves
// Add both halves
// Square the sum
// If result equals original number → Tech Number
// Write a program to:
// Count digits
// If digits are even, split the number
// Find sum of both halves
// Square the sum
// Display intermediate values
// Check and print result
// Input:
// 2025
// Output:
// First Half = 20
// Second Half = 25
// Sum = 45
// Square = 2025
// Tech Number


let a5=prompt("enter")
let f5=""
let l5=""
if (a5.length%2==0){
    for (let i=0;i<a5.length;i++){
        let m=a5.length/2
        if (i<m){
            f5+=a5[i]
        }
        else{
            l5+=a5[i]
        }
    }
}
let sum=Number(f5)+Number(l5)
let sq=sum**2

    console.log("First Half = ",f5)
    console.log("Second Half = ",l5)
    console.log("Sum = ",sum)
    console.log("Square = ",sq)

    if (sq==Number(a5)){
        console.log("Tech Number")
    }
    else{
        console.log("Not a Tech Number")
    }
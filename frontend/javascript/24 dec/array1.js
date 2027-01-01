// 1.
// Mountain Hiking Elevation Analysis
// Problem Statement
// A trekking company records the elevation (in meters) reached by a hiker at different checkpoints during a mountain climb.
// A checkpoint is considered a peak checkpoint if its elevation is not smaller than its adjacent checkpoints.
// Given an array elevation[] of size N, find the index of any one peak checkpoint.
// Test Case 1
// Input:
// elevation = [1200, 1450, 1700, 1600, 1500]
// Output:
// 2
// Explanation:
// 1700 is greater than both adjacent values 1450 and 1600.
// Test Case 2
// Input:
// elevation = [800, 900, 950, 1000]
// Output:
// 3
// Explanation:
// Last element can also be a peak because it has no right neighbor.
// Test Case 3
// Input:
// elevation = [3000]
// Output:
// 0

// Explanation:
// Single element is always a peak.
let a1=prompt("enter the list").split(' ').map(Number)
if (a1.length===1){
    console.log(0)
}
else{
for (let i=0;i<a1.length;i++){
    if ((i!==0 && i!=a1.length-1) && (a1[i-1]<a1[i] && a1[i+1]<a1[i])){
        console.log(i)
        break
    }
    else if (i===0 && a1[i]>a1[i+1]){
        console.log(i)
        break
    }
    else if (i===a1.length-1 && a1[i]>a1[i-1]){
        console.log(i)
        break
    }
}
}
// 2.
// Smart City Traffic Peak Load Analyzer
// Problem Statement
// A smart city monitors traffic density at different time intervals in a day.
// An element is called a peak traffic point if it is greater than or equal to its adjacent elements.
// You are given an array traffic[] of size N.
// Tasks:
// Find all peak elements
// Calculate the sum of all peak traffic values
// Find the product of all peak traffic values
// Return the maximum peak value
// Note:
// If only one element exists, it is the only peak.
// Test Case 1
// Input:
// traffic = [10, 50, 30, 70, 60, 90, 80]
// Output:
// Peaks = [50, 70, 90]
// Sum = 210
// Product = 315000
// Max Peak = 90
// Test Case 2
// Input:
// traffic = [100, 200, 150, 180, 170]
// Output:
// Peaks = [200, 180]
// Sum = 380
// Product = 36000
// Max Peak = 200
// Test Case 3
// Input:
// traffic = [5]
// Output:
// Peaks = [5]
// Sum = 5
// Product = 5
// Max Peak = 5


let a2=prompt("enter the list").split(' ').map(Number)
let p2=[]
let s2=0
let pro2=1
let maxp=a2[0]
if (a2.length===1){
    p2.push(a2[0])
    s2 = a2[0]
    pro2 = a2[0]
    maxp = a2[0]
}
else{
    for (let i=0;i<a2.length;i++){
        if ((i!=0 && i!=a2.length-1) && (a2[i]>a2[i-1] && a2[i]>a2[i+1])){
            p2.push(a2[i])
            s2+=a2[i]
            pro2*=a2[i]
            if (a2[i]>maxp){
                maxp=a2[i]
            }
        }
        else if (i===0 && a2[i]>a2[i+1]){
            p2.push(a2[i])
            s2+=a2[i]
            pro2*=a2[i]
            if (a2[i]>maxp){
                maxp=a2[i]
            }
        }
        else if (i===a2.length-1 && a2[i]>a2[i-1]){
            p2.push(a2[i])
            s2+=a2[i]
            pro2*=a2[i]
            if (a2[i]>maxp){
                maxp=a2[i]
            }
        }
}
}
console.log("Peaks",p2)
console.log("Sum",s2)
console.log("Products",pro2)
console.log("Max Peaks",maxp)

// 3.
// Industrial Sensor Peak Energy Monitoring System

// Problem Statement

// A factory machine records energy consumption at regular intervals.

// A peak is defined as a value greater than or equal to its neighbors.

// Tasks:

// Find all peak energy values
// Compute sum of squares of peak values
// Compute average of peak values
// Return difference between max peak and min peak
// If no peaks, return -1

// Test Case 1

// Input:
// energy = [20, 40, 30, 60, 50]

// Output:
// Peaks = [40, 60]
// Sum of squares = 5200
// Average = 50
// Difference = 20

// Test Case 2

// Input:
// energy = [10, 20, 15, 25, 20, 30]

// Output:
// Peaks = [20, 25, 30]
// Sum of squares = 1525
// Average = 25
// Difference = 10

// Test Case 3

// Input:
// energy = [5]

// Output:
// Peaks = [5]
// Sum of squares = 25
// Average = 5
// Difference = 0


let a3=prompt("enter the list").split(' ').map(Number)
let p3=[]
let s3=0
let ss3=0
let avg3=1
let maxp3=a3[0]
let minp3=a3[0]
if (a3.length===1){
    console.log("Peaks = ",[a[0]])
    console.log("Sum of squares = ",a[0]**2)
    console.log("Average = ",a[0])
    console.log("Difference = ",0)
}
else{
    for (let i=0;i<a3.length;i++){
        if ((i!=0&& i!=a3.length) && (a3[i]>a3[i-1] && a3[i]>a3[i+1])){
            p3.push(a3[i])
            s3+=(a3[i]**2)
            ss3+=a3[i]
            if (a3[i]>maxp3){
                maxp3=a3[i]
            }
            if (a3[i]<minp3){
                minp3=a3[i]
            }
        }
        else if (i===0 && a2[i]>a2[i+1]){
            p3.push(a3[i])
            s2+=(a3[i]**2)
            ss3+=a3[i]
            if (a3[i]>maxp3){
                maxp3=a3[i]
            }
            if (a3[i]<minp3){
                minp3=a3[i]
            }
        }
        else if (i===a1.length-1 && a2[i]>a2[i-1]){
            p3.push(a3[i])
            s2+=(a3[i]**2)
            ss3+=a3[i]
            if (a3[i]>maxp3){
                maxp3=a3[i]
            }
            if (a3[i]<minp3){
                minp3=a3[i]
            }
        }
}
}
console.log("Peaks = ",p3)
console.log("Sum of squares = ",s3)
console.log("Average = ",ss3/p3.length)
console.log("Difference = ",maxp3-minp3)
if (p3.length===0){
    console.log(-1)
}

// 4.
// Problem: Sum of Leaders in an Array After Filtering Invalid Data (Python)
// Definition
// A company collects daily performance scores of employees. However, the dataset may contain invalid entries.
// An element is called a leader if:
// It is greater than all elements to its right side
// The element must be valid, i.e., it should not be:
// Negative number
// Zero
// Rightmost valid element is always considered a leader.
// Input Format
// First line → integer n
// Second line → n space-separated integers
// Output Format
// Single integer → sum of all valid leader elements
// If no valid elements exist → return -1
// Rules
// Before finding leaders:
// Ignore all negative values and zeros
// Work only on positive numbers
// Then find leaders from the filtered sequence
// Test Case 1
// Input:
// 8
// 16 0 17 4 -3 3 5 2
// Processing:
// Filtered array:
// [16, 17, 4, 3, 5, 2]
// Leaders:
// [17, 5, 2]
// Output:
// 24
// Test Case 2
// Input:
// 6
// -1 0 -5 0 -2 -3
// Output:
// -1
// Test Case 3
// Input:
// 5
// 10 20 30 40 50
// Processing:
// Filtered array:
// [10, 20, 30, 40, 50]
// Leaders:
// [50]
// Output:
// 50

let a4=prompt("enter the list").split(" ").map(Number)
let filtered_aray=[]
let leaders4=[]

for (e of a4){
    if (!(e<=0)){
        filtered_aray.push(e)
    }
}
if (filtered_aray.length>=1){
    console.log("Processing:")
    console.log(" Filtered array:");
    console.log(filtered_aray)    
}
for(let i=0;i<filtered_aray.length;i++){
    if (i===filtered_aray.length-1){
        leaders4.push(filtered_aray[i])
        continue;
    }
    let temp=0
    for (let j=i+1;j<filtered_aray.length;j++){
        if (filtered_aray[j]>filtered_aray[i]){
            temp=1
            break
        }
    }
    if (temp===0){
        leaders4.push(filtered_aray[i])
    }
}
if (leaders4.length===0){
    console.log(-1)
}
else{
    console.log("Leaders:")
    console.log(leaders4)
    
    let total = 0;

    for (let i=0; i < leaders4.length; i++) {
        total += leaders4[i];
    }
console.log(total);
}
// 5.
// Given an unsorted array arr[] of size N having both negative and positive integers.
// The task is place all negative element at the end of array without changing the order 
// of positive element and negative element.
// Example 1:
// Input :
// N = 8
// arr[] = {1, -1, 3, 2, -7, -5, 11, 6 }
// Output :
// 1  3  2  11  6  -1  -7  -5
// Example 2:
// Input :
// N=8
// arr[] = {-5, 7, -3, -4, 9, 10, -1, 11}
// Output :
// 7  9  10  11  -5  -3  -4  -1
let a5=prompt("enter the list").split(" ").map(Number)
let pos=[]
let neg=[]

for (e of a5){
    if (e<=0){
        neg.push(e)
    }
    else{
        pos.push(e)
    }
}
console.log(pos.concat(neg));


// 6.
// A security system logs employee entry IDs during a day.
// Only prime-numbered IDs are considered valid VIP entries.
// Tasks:
// Extract all prime IDs from the list
// Find the sum of prime IDs
// Find the maximum prime ID
// Count how many prime entries exist
// Input:
// A list of integers (may contain duplicates and non-prime numbers)
// Example 1
// Input:
// [12, 5, 7, 9, 11, 14, 17]
// Output:
// Prime IDs = [5, 7, 11, 17]
// Sum = 40
// Max = 17
// Count = 4
// Example 2
// Input:
// [4, 6, 8, 10]
// Output:
// Prime IDs = []
// Sum = 0
// Max = -1
// Count = 0

let a6=prompt("enter the list").split(" ").map(Number)
let prime =[]
let sum=0
let max=-1
let c=0
for (e of a6){
    if(e<2){
        continue
    }
    let temp=0
    for (let i=2;i<e**0.5;i++){
        if (e%i===0){
            temp=1
            break
        }
    }
    if (temp===0){
        prime.push(e)
        sum+=e
        c++
        if (e>max){max=e}

    }
}
console.log("Prime IDs = ",prime)
console.log("Sum = ",sum)
console.log("Max = ",max)
console.log("Count = ",c)
// 7.
// Factory Production – Factorial Expansion List
// Problem Statement
// A factory produces items where production capacity is defined using factorial growth.
// Given a list of numbers, replace each number with its factorial value.
// Then perform analysis on the resulting list.
// Tasks:
// Convert each element to factorial
// Find sum of all factorial values
// Find maximum factorial value
// Count how many factorial values are even
// Input:
// A list of integers
// Example 1
// Input:
// [3, 4, 5]
// Processing:
// 3! = 6
// 4! = 24
// 5! = 120
// Output:
// [6, 24, 120]
// Sum = 150
// Max = 120
// Even Count = 3

let a7=prompt("enter the list").split(" ").map(Number)
let res=[]
let sum7=0
let max7=0
let c7=0
function recursion (n){
    if (n===0 || n===1){
        return 1
    }
    return n*recursion(n-1)
}
for (e of a7){
    res.push(recursion(e))
}
for (e of res){
    sum7+=e
    if (max7<e){
        max7=e
    }
    if (e%2===0){
        c7++
    }
}
console.log(res)
console.log("Sum = ",sum7)
console.log("Max = ",max7)
console.log("Count = ",c7)

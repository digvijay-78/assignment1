// 1. Smart Log File Error Pattern Detector

// A cybersecurity company stores server logs containing repeated system activity characters.

// To detect suspicious looping behavior, the analytics team wants a Python program that finds the longest 
// repeating substring present in the log file.

// If multiple substrings have the same length, print the first one found.

//  Input:

// text
// abcabcbb


// Output:

// text
// abc

let a1=prompt("enter")
let _a=new Set()
let l=0
let r=0
let maxlen=0
let maxstr=""
while (r<a1.length){
    if (_a.has(a1[r])){
        _a.delete(a1[l])
        l++
    }
    else{
        _a.add(a1[r])
        let currlen=r-l+1
if (currlen>maxlen){
    maxlen=currlen
    maxstr=a1.slice(l,r+1)
}
        r++
    }
}
console.log(maxstr)





// ---

// # 2. AI Auto-Correct Consecutive Word Remover

// An AI-powered typing assistant often captures duplicate consecutive words while converting speech into text.

// The company wants a Python program that removes only consecutive duplicate words while preserving the original sentence structure.

// ### Input:

// text
// hello hello hello team meeting meeting started
// ### Output:

// text
// hello team meeting started

let a2=prompt("enter the text").split(" ")
let a2final=a2[0]+" "

for (let i=1;i<a2.length;i++){
    let prev=a2[i-1]
    if (prev===a2[i]){
        continue
    }
    else{
        a2final+=a2[i]+" "
    }
}
console.log(a2final.trim())


// ---

// # 3. Secure Banking Transaction Analyzer
// A banking server generates encrypted transaction IDs using letters and digits.
// The fraud detection team wants a Python program to find the first digit that does not repeat in the transaction ID.
// If no unique digit exists, print:
// text
// No unique digit found
// ### Input:
// text
// A122334455667789

// ### Output:
// text
// 8

let a3=prompt("enter")
let c=0
for (let i=0;i<a3.length;i++){
    if (!(a3[i]>="0" && a3[i]<="9")){
        continue
    }
    let temp=false
    for (let  j=0;j<a3.length;j++){
        if (i!==j && a3[i]===a3[j] ){
            temp = true
            break
        }
    }
    if (temp===false){
        c=a3[i]
        break
    }
}
if (c==0){
    console.log("No unique digit found");
}
else{
    console.log(c);
}

// ---

// # 4. Cloud Storage Duplicate File Name Resolver
// A cloud storage company stores uploaded filenames from users.
// Sometimes multiple duplicate filenames are uploaded.

// The system should:

// * Keep the first occurrence unchanged
// * Add (1), (2), (3)... for duplicates

// ### Input:

// text
// file file image file image data
// ### Output:
// text
// file file(1) image file(2) image(1) data

let a4=prompt("enter the text").split(" ")
let a4final=a4[0]+" "
let count={}
count[a4[0]]=0
for (let i=1;i<a4.length;i++){
    
    if (a4[i] in count){
        count[a4[i]]+=1
        a4final+=a4[i]+"("+count[a4[i]]+")"
    }
    else{
        count[a4[i]]=0
        a4final+=a4[i]+" "
    }
}
console.log(a4final.trim())


// ---
// # 5. Social Media Hashtag Trend Window
// A social media company wants to analyze the smallest substring containing all unique characters from a hashtag.
// ### Input:
// text
// aabcbcdbca
// ### Output:
// text
// dbca
// ### Explanation:
// dbca contains all unique characters: a,b,c,d
// ---
let a5=prompt("enter the text")
let sa5= new Set(a5)
let required = sa5.size
let minlen= Infinity
let minstr= ""
let count =new Map()
l=0
r=0
res=""
let formed = 0
while (r<a5.length){
    count.set(a5[r],(count.get(a5[r])||0)+1)
    if (count.get(a5[r]) === 1){
    formed++
}
    if (formed === required){
        if (minlen>formed){
            minlen=formed
            minstr=a5.slice(l,r)
        }

    }
    r++
}



// # 6. AI Chat Toxic Pattern Detector
// An AI moderation system wants to detect whether a sentence contains three consecutive repeating characters.
// If found:
// text
// Spam Pattern Found
// Else:
// text
// Clean Message
// ### Input:
// text
// heyyy broooo welcome
// ### Output:
// text
// Spam Pattern Found

a6=prompt("enter the text").split()
let res6=0

for (let i=0;i<a6.length;i++){
    let temp=0
    for (let j=0;j<a6[i].length;j++){
        if (j!=0 && a6[i][j]==a6[i][j-1]){
            temp+=1
        }
        else{
            temp=0
        }
    if (temp>=2){
        res6=1
        break
    }
}
    if (res6===1){
        break
    }
}
if (res6=1){
    console.log("Spam Pattern Found")
}
else{
    console.log("Clean Message")    
}

// ---

// # 7. Enterprise Password Pattern Strength Analyzer
// A cybersecurity company wants to validate advanced 
// passwords.
// ## Conditions:
// * Minimum 10 characters
// * At least:

//   * 1 uppercase letter
//   * 1 lowercase letter
//   * 1 digit
//   * 1 special character
// * No consecutive repeating characters
// * No spaces allowed

// ### Input:

// text
// Pyth@n1234


// ### Output:

// text
// Strong Password


// ### Input:

// text
// Paaass@12


// ### Output:

// text
// Weak Password

let a7=prompt("enter the text")
let res7=false
let u=0
let lower=0
let digit=0
let special=0
let repeat=0
let space=0
if (a7.length<10){
    console.log("Weak Password")
}
else{
    for (let i=0;i<a7.length;i++){
        if(a7[i-1]===a7[i] && i!=0){
            repeat=1
        }
        if (a7[i]===" "){
            space=1
        }
        else if ("a"<=a7[i] && a7[i]<="z"){
            lower=1
        }
        else if("A"<=a7[i] && a7[i]<="Z"){
            u=1
        }
        else if (a7[i]>="0" && a7[i]<="9"){
            digit=1
        }
        else{
            special=1
        }
        
    }
}

if (a7.length>=10 
    && u===1 
    && lower===1
     && digit===1 
     && special===1 && repeat===0 
    && space===0){
    console.log("Strong Password")
}
else{
    console.log("Weak Password")
}

// ---

// # 8. Intelligent Search Query Compressor

// A search engine company wants to compress user queries.

// ## Rules:

// * Count frequency of each character
// * Display characters in sorted order
// * Ignore spaces
// * Case insensitive

// ### Input:

// text
// Google Search


// ### Output:

// text
// a1c1e2g2h1l1o2r1s1t1
let a8=prompt("enter the text").toLowerCase()
let mat="abcdefghijklmnopqrstuvwxyz"
let reqdict={}
let res=""
for (let i=0;i<mat.length;i++){
    reqdict[mat[i]]=0
}

for (let i=0;i<a8.length;i++){
    if (a8[i]>="a" && a8[i]<="z"){
        reqdict[a8[i]]+=1
    }
}
for (let i=0;i<mat.length;i++){
    if (reqdict[mat[i]]!==0){
        res+=mat[i]+reqdict[mat[i]]
    }
}
console.log(res)
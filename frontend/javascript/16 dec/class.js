// console.log("10"+"20")//1020
// console.log("10"+20)//1020
// console.log(10+"20"+5)//10205
// console.log(10+20+"5")//305
// a=10+20+"5"
// console.log(typeof a)//string
// console.log("10"-5)//5
// console.log("10"*3)//30
// console.log("10"/2)//5




// // x=10
// // console.log(x)//
// // console.log(typeof x)//num


// x=String(10)
// console.log(x)//
// console.log(typeof x)//str


// x=String(undefined)
// console.log(x)//undefined
// console.log(typeof x)//str

// x=String(true)
// console.log(x)//true
// console.log(typeof x)//str
// console.log("apple"=="apple")//true
// console.log("a"=="b")//false

// let x=true
// let y=false
// console.log(x)
// console.log(typeof x)

// console.log(y)
// console.log(typeof y)
// // true
// // boolean
// // false
// // boolean


// console.log(Boolean(0))
// console.log(Boolean(""))
// console.log(Boolean(null))
// console.log(Boolean(undefined))
// console.log(Boolean(NaN))
// //false

// console.log(Boolean(10))
// console.log(Boolean("helo"))
// console.log(Boolean("false"))
// console.log(Boolean("0"))
// console.log(Boolean([]))
// console.log(Boolean({}))
// //true

// console.log(Boolean(!0))//true
// console.log(Boolean(!!0))//false


// a=10
// b=20
// c=a+b
// console.log(c)//30
// console.log(a>b && a>c)//false
// //h/w complete all the operators in js



// a=10
// ++a
// console.log(a)//11

// a=10
// a++
// console.log(a)//11



// a=10
// y=++a
// console.log(a)//11
// console.log(y)//11


// a=10
// y=a++
// console.log(a)//11
// console.log(y)//10


// a=10
// --a
// console.log(a)//9

// a=10
// a--
// console.log(a)//9





// a=10
// y=a--
// console.log(a)//9
// console.log(y)//10


// // console.log(10++)//only work on variable
// // //SyntaxError: Invalid left-hand side expression in postfix operation



// a=5
// console.log(a++)//5
// a=5
// console.log(++a)//6




// a=5
// b=7
// if (a>b){
//     console.log("a is greater")
// }
// else{
//      console.log("b is greater")
// }
// //b is greater



// a=prompt("enter value a")
// b=prompt("enter value b")

// if (a>b){
//     console.log("a is greater")
// }
// else{
//      console.log("b is greater")
// }
// // enter value a100
// // enter value b200
// // b is greater



// a=Number(prompt("enter value a"))
// b=Number(prompt("enter value b"))

// if (a>b){
//     console.log("a is greater")
// }
// else{
//      console.log("b is greater")
// }




// console.log(10==10)//true
// console.log(10=="10")//true
// console.log(0==false)//true 
// console.log(1==true)//true 
// console.log(10==true)//false
// console.log(null==undefined)//true



// console.log(10===10)//true
// console.log(10==="10")//false
// console.log(0===false)//false
// console.log(1===true)//false
// console.log(10===true)//false
// console.log(null===undefined)//false


// console.log(typeof null)//object
// console.log(typeof undefined)//undefined


// console.log(10!="10")//false
// console.log(10!=="10")//true




// a=10
// b=20
// x=a>b?a:b
// console.log("greater is ",x)//greater is  20


// a=1
// while (a<=5) {
//     console.log(a)
//     a++
// }


// for (a=1;a<=10;a++) {
//     console.log(a)
// }

// for (a=20;a>=0;a-=3) {
//     console.log(a)
    
// }


a=1000
do{
    console.log(a)
    a++
}while (a<=10)
console.log("out if loop")
//1
// 2
// 3
// 4
// 5
// 6
// 7
// 8
// 9
// 10
// out if loop
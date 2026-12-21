// function add(a,b){
//     let res=a+b
//     console.log(res)//30
//  }
//  let r=add(10,20)
//  console.log("sum is ",r)//undefiend


//  function add(a,b){
//     let res=a+b
//     return res
//  }
//  let r=add(10,20)
//  console.log("sum is ",r)//sum is  30



//  function get(){
//     return{
//         name:"abc",
//         age:20,
//         co:"js"
//     }
//  }
//  let student=get()
//  console.log(student.name)//abc
//  console.log(student.age)//20

// function cal(number){
//     return number*number
// }
// console.log(cal(4))//16




// const add=function(a,b){
//     return a+b
// }
// console.log(add(20))//30


// const add=function calculateadd(a,b){
//     return a+b
// }
// console.log(add(20))//30


// const f=function calculatefactorial(n){
//     if (n<=1){
//         return 1
//     }
//     return n*calculatefactorial(n-1)
// }
// console.log(f(5))//120


// add()
// const add=function add(){
//     console.log("heyyyy")
// }//error


// function add(a,b){
//     return a+b
// }//normal

// const add=(a,b)=>{
//     return a+b
// }
// console.log(add(5,10))//15


// function sq(n){
//     return n*n
// }
// console.log(sq(5))//25

// const x=n=> n*n
// console.log(x(5))//25


// let x=s=>s.length
// console.log(x("str"))//3


// let cal=(a,b)=> {
//     let sum=a+b
//     let product=a*b
//     console.log("sum is ",sum)//9
//     return product
// }
// console.log(cal(5,4))//20


// let getstudent =()=> ({
//     name:"dep",
//     co:"java"
// })
// console.log(getstudent())//{ name: 'dep', co: 'java' }



// function greet(name="guest"){
//     console.log("hello",name)
// }
// greet("dipu")//hello depu
// greet()//hello guest



// function display(first,second,...rem){
//     console.log(first)
//     console.log(second)
//     console.log("all left value",rem)
// }
// display(10,20,30,40,50,60)

// // 10
// // 20
// // all left value [ 30, 40, 50, 60 ]


// function display(){
//     console.log(arguments)
//     console.log(arguments?.[0])
// }
// display(10,20,30,40,50,60)

// // [Arguments] { '0': 10, '1': 20, '2': 30, '3': 40, '4': 50, '5': 60 }
// // 10


//  d=()=>{
//     console.log(arguments)
//     console.log(arguments?.[0])
// }
// display(10,20,30,40,50,60)//ReferenceError: display is not defined



// function processusr(name,callback){
//     console.log("processing user",name)
//     callback()
// }
// function completed(){
//     console.log("processing completed")
// }
// processusr("deep",completed)

// // processing user deep
// // processing completed




// function cal(a,b,operation){
//    return operation(a,b)
// }
// function add(a,b){
//     return a+b
// }

// function mul(a,b){
//     return a*b
// }
// console.log(cal(10,5,add))//15
// console.log(cal(10,5,mul))//50



// console.log("hello")
// setTimeout(function(){
//     console.log("inside Function")
// },3000)

// console.log("byeeee")
// // hello
// // byeeee wait for 3000 sec then will run
// // inside Function




// function displaymessage(){
//     console.log("inside Function")
// }

// console.log("hello")
// setTimeout(displaymessage,3000)

// console.log("byeeee")
// // hello
// // byeeee wait for 3000 sec then will run
// // inside Function



// console.log("hello")
// setTimeout(()=>{
//     console.log("inside Function")
// },3000)

// console.log("byeeee")
// // hello
// // byeeee wait for 3000 sec then will run
// // inside Function



// function greet(name){
//     console.log("hello",name)
// }
// setTimeout(greet,3000,"deep")

// console.log("byeeee")
// // byeeee
// // hello deep



// console.log("code started")
// setInterval(function(){
//     console.log("sunnn rahe hoooo")
// },2000)
// console.log("byee");


console.log("code started")
count=0
setInterval(function(){
    console.log(count)
    count++
},2000)
console.log("byee");
//code started
// byee
// 0
// 1
// 2
// 3

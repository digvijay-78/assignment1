// a=3
// switch (a){
//     case 1:
//         console.log("one")
//         break
//     case 2:
//         console.log("2")
//         break
//     case 3:
//         console.log("3eee")
//         break
//     default :
//     console.log("do")
// }//3ee





// a=1
// switch (a){
//     case 1:
//         console.log("one")
//     case 2:
//         console.log("2")
//         break
//     case 3:
//         console.log("3eee")
//         break
//     default :
//     console.log("do")
// }//one 
// //2


// let stuname=null
// let displayname=stuname??"guest"
// console.log(displayname)//guest
// console.log(null??"def")//def
// console.log(0??"def")//0
// console.log(false??"def")//false
// console.log(undefined??"def")//def
// console.log(""??"def")//""
// console.log(10??"def")//10


// let user={
//     name:"",
//     age:0,
//     email:null
// }
// let name=user.name??"guest"
// let age=user.age??18
// let mail=user.email??"not provided"
// console.log(name)
// console.log(age)
// console.log(mail)

// // 0
// // not provided



// let product={
//     name:"laptop",
//     price:1110
// }
// console.log( product.name??"unknown")
// console.log( product.price??0)
// console.log( dis=product.dis??0)
// console.log( product.stock??"info unavailable")
// // laptop
// // 1110
// // 0
// // info unavailable




// function getuserage(){
//     return null
// }
// let age=getuserage()??18
// console.log(age)//18



// function display(message){
//     finalmessage=message?? "welcome"
//     console.log(finalmessage)
// }
// display("heyyy")//heyy
// display()//undefiend
// display()//welcome
// display("")//""


// // heyyy
// // welcome
// // welcome


// let stu={
//     name:"deep",
//     age:30
// }
// console.log(stu.name)
// console.log(stu.age)
// console.log(stu.address)//undefiend
// console.log(stu.address.city)//will throgh an error
// //TypeError: Cannot read properties of undefined (reading 'city')



// let stu={
//     name:"deep",
//     age:30
// }
// console.log(stu.name)
// console.log(stu.age)
// console.log(stu.address)//undefiend
// console.log(stu.address?.city)//undefiend





// let emp={
//     name:"deep",
//     dept:{
//         "dname":"it",
//         "dlocation":"indore"
//     }
// }
// console.log(emp.name)
// console.log(emp.dept?.dname)
// console.log(emp.dept?.dlocation)
// console.log(emp.dept?.category)
// // deep
// // it
// // indore
// // undefined

// let stu={
//     id:101,
//     name:"deep",
//     contact:{
//         add:{
//             city:"indore",
//             state:"MP"
//         }
//     }
// }
// console.log(stu.name)//deep
// console.log(stu.contact?.add)//{ city: 'indore', state: 'MP' }
// console.log(stu.contact?.add?.city)//indore


// let arr=["red","blue","black"]
// console.log(arr[0])
// let arr1
// console.log(arr1?.[0])



// let student=[
//     {name:"dipu",marks:90},
//     {name:"rash",marks:40},
//     {name:"katappa",marks:50}
// ]
// console.log(student?.[0])//{ name: 'dipu', marks: 90 }
// console.log(student?.[3]?.name)//undefiend


// let student={name:"dipu"}
// let city =student?.add?.city??"city not available"
// console.log(city)//city not available



// let arr=[10,20,30]
// console.log(typeof arr)//object
// console.log(arr instanceof Array)//true
// console.log(arr instanceof Object)//true
// console.log(arr instanceof String)//false



// let a=10
// let b= new Number (20)
// console.log(typeof a)//Number
// console.log(typeof b)//object
// console.log(a instanceof Number)//false
// console.log(b instanceof Number)//true

// let s1="hello"
// let s2=new String("byeeee")
// console.log(typeof s1)//str
// console.log(typeof s2)//object
// console.log(s1 instanceof String)//false
// console.log(s2 instanceof String)//true




// let stu={
//     name:"abc",
//     age:30,
//     course:"java"
// }
// console.log("name" in stu)//true
// console.log("city" in stu)//false
// console.log("city  " in stu)//false
// console.log("course" in stu)//true




function hello(name,age,co){
    console.log("name",name)
    console.log("age",age)
    console.log("course",co)
}
hello()
// name undefined
// age undefined
// course undefined
hello("deep",12,"12")
// name deep
// age 12
// course 12
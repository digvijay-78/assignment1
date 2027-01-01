// Dom manipulation
// html se element select krna 
// text badalna
// html badalna
// css badalna
// attributes change krna 
// events listeners




//////////// ??? ways to select
// document.querySelector//first way
// document.getElementById//by id second way
// document.getElementsByClassName// third way


//*** get by id
// let abc=document.getElementById("abc")
// console.log(abc)
// console.dir(abc)//internal of any tag

//** *get by class 
// here we have list type structure but not a list(//html collections)


// let abc=document.getElementsByClassName("abc")
// console.log(abc)
// HTMLCollection(3) [h1.abc, h1.abc, h1.abc]
// 0
// : 
// h1.abc
// 1
// : 
// h1.abc
// 2
// : 
// h1.abc
// length
// : 
// 3


//** *Query selector 
// it selects the first element

// let abc=document.querySelector("h1");
// console.dir(abc)



//** * Query selectorALL
// array like structure (node list)


// let abc=document.querySelectorAll("h1");


///abc//console.log likhne ki zaruat nahi hai variable kaa naam nahi likhenge toh bhi search krke chal jaata hai
// NodeList(3) [h1.abc, h1.abc, h1.abc]
// 0
// : 
// h1.abc
// 1
// : 
// h1.abc
// 2
// : 
// h1.abc
// length
// : 
// 3
// [[Prototype]]
// : 
// NodeList





//!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
//**dom manupulating

// let h1=document.querySelector("h1");
// console.dir(h1)
// h1.textContent="chal bhai dom manupulating sikh"
// h1.innerHTML="baki sab first class hia"



// let h1=document.querySelector("h1");
// h1.innerHTML="<i>heyyyyy</>"
// //will convert into italic 

// h1.hidden=true//hide the text




//??? set and get and remove

// let a=document.querySelector("a");
// a.href="https://www.youtube.com/"


// let a=document.querySelector("a");
// a.setAttribute("href","https://www.youtube.com/")


// let img=document.querySelector("img");
// img.setAttribute("src","https://images.unsplash.com/photo-1797239887824-bcde9f56bbb6?q=80&w=871&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D");


// let a=document.querySelector("a")
// console.log(a.getAttribute("href"))



// let a=document.querySelector("a")
// a.removeAttribute("href")

//??? Dynamic DOM
//create element
//append/pretend karo jaha bhi element chahiye waha
 
// let h1=document.createElement("h1")
// h1.textContent="hello jii"
//  document.body.append(h1)
// document.body.prepend(h1)

// document.querySelector("body").prepend(h1)


// let h1=document.createElement("h1")
// h1.textContent="bahar kaa banda "
// document.querySelector("div").appendChild(h1)//bot
// document.querySelector("div").append(h1)//bottom
// document.querySelector("div").prepend(h1)//top




//?? Js se CSS badalna

// let h1=document.querySelector("h1")
// // h1.style.color="red"
// // h1.style.background="pink"
// // h1.style.textTransform="capitalize"
// // h1.classList.add("hulu")
// // h1.classList.remove("hulu")
// h1.classList.toggle("hulu")//hati hogi toh laga dega lagi hogi toh hata dega 


//!!!!!
//theory question of Dom
//what is Dom?how does it represent the html structure
//name the types of nodes in dom tree
//what is the differnce b/w element node and a text node 
//what is the diffence b/w getby id and query selector
// what does get element by class return ?is it an array
// what is the diffenrce b/w innertext , text content, and innerhtml
// when should you use text content intead of innertext
// how do you get src of the img using js
// what does setAttribute ()do ?
//what does create element() do ? what it return 
// what is the diffenece b/w appendchild and prepend
// can you remove an element using remove child ()?
//what is the diffence b/w .classList add() and classlist.toggle()?



//!! Day 2
//?? Events and events handling

// browser pr kuch bhi karo event raise hoga 
// event lister -> reaction to an action

//** click event */
// let h1=document.querySelector("h1")
// h1.addEventListener("click",function(){
//     h1.style.color="red"
// })
// // select the paragraph first
// // let h1=document.querySelector("h1")



// function dblclick(){
//     p.style.color="green"
// }
// let p=document.querySelector("p")
// p.addEventListener("dblclick",dblclick)

// p.removeEventListener("dblclick",dblclick)

//** input event  */ 
// let input= document.querySelector("input")
// input.addEventListener("input",function (evt) {
//     console.log(evt.data)
// })

// let input=document.querySelector("input")
// input.addEventListener("input",function (details) {
//     if(details.data!== null){
//         console.log(details.data)
//     }    
// })


//** change event */
// change input tab chalta hai jab apka koi input select 
// yaaa text area mein koi change aa jaye 

// let sel=document.querySelector("select")
// let device=document.querySelector("#device")
// sel.addEventListener("change",function(details){
//     // console.log(details.target.value)
//     // device.textContent="Device selected"
//     device.textContent=`${details.target.value} Device selected`
// })


//!! 29 dec
//?? event continue 

// let h=document.querySelector("h1")

// window.addEventListener("keydown",function (details) {
//     // console.log(details)
//     if (details.key===" "){
//          h.textContent="SPC"
//     }
//     else{
//     h.textContent=details.key
// } 
// })

let btn=document.querySelector("#btn")
let fileinp=document.querySelector("#fileid")

btn.addEventListener("click",function () {
    fileinp.click()  
})

fileinp.addEventListener("change",function (dets) {
    // console.log(dets.target.files[0].name) 
    const file=dets.target.files
    if (file){ 
    btn.textContent=file.name}
})
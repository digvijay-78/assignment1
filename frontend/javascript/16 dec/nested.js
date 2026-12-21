// NOTE: Complete all the following assignments using Nested if-else statements only.

// 1. A bank wants to automate its loan approval process. The system should take salary,
// credit score, and number of existing loans as input. If the salary is greater than or equal to 30000,
// then it should check the credit score. If the credit score is greater than or equal to 750,
//  the loan should be approved. Otherwise, it should check the number of existing loans.
// If the existing loans are less than 2, the loan should be conditionally approved; otherwise, it should be rejected.
// If the salary is less than 30000, the loan should be rejected. Display the final loan status.

// Input:
// Salary = 40000
// Credit Score = 720
// Existing Loans = 1

// Output:
// Loan Status = Conditional Approval


let salary=Number(prompt("Salary = "))
let score=Number(prompt("Credit Score = "))
let loan=Number(prompt(" Existing Loans = "))

if (salary>= 30000){
    if (score>=750){
        console.log("Loan Status = Approval")
    }
    else{
        if (loan<2){
            console.log("Loan Status = Conditional Approval")
        }
        else{
            console.log("Loan Status = Rejected")
        }
    }
}
else{
    console.log("Loan Status = Rejected")
}


// 2. An e-commerce website provides discounts based on the cart value and user type.
// The system should take cart value and user type (premium or regular) as input.
//  If the cart value is greater than or equal to 5000, then check the user type. If the user is premium,
//  apply a 20% discount; otherwise, apply a 10% discount. If the cart value is less than 5000,
// then check if it is greater than or equal to 2000. If yes, apply a 5% discount; otherwise,
// no discount is applied. Display the final payable amount.
// Input:
// Cart Value = 6000
// User Type = Premium
// Output:
// Final Amount = 4800
let val=Number(prompt("Cart Value = "))
let type=(prompt("User Type = "))
if (val>=5000){
    if (type.toLowerCase()=="premium"){
        console.log("Final Amount =",val-(val*0.20))
    }
    else{
        console.log("Final Amount =",val-(val*0.10))
    }
}
else{
    if (val>=2000){
        console.log("Final Amount =",val-(val*0.05))
    }
    else{
        console.log("Final Amount =",val)
    }
}

// 3. A smart electricity monitoring system categorizes usage levels for better energy management.
// The system should take the number of units consumed as input. If the units are greater than or equal to 100, 
// then check further.If the units are greater than or equal to 300, assign "High Usage". Otherwise, check again.
// If the units are greater than or equal to 200, assign "Moderate Usage"; otherwise, assign "Normal Usage".
//  If the units are less than 100, assign "Low Usage". Display the usage category.

// Input:
// Units = 220

// Output:
// Usage Category = Moderate Usage
let units=Number(prompt("Units = "))
if (units>=100){
    if (units>=300){
        console.log('Usage Category = High Usage ')
    }
    else{
        if (units>=200){
            console.log('Usage Category = Moderate Usage')
        }
        else{
            console.log('Usage Category = Normal Usage')
        }
    }
}
else{
    console.log('Usage Category = Low Usage')
}
// 4. A gym provides personalized plans based on age, weight, and fitness goal.
// The system should take age, weight, and goal (weight loss or muscle gain) as input.
//  If the age is greater than or equal to 18, then check the weight. If the weight is greater than or
//  equal to 80, then check the goal. If the goal is "weight loss", assign "Cardio Plan"; otherwise, assign
// "Strength Plan". If the weight is less than 80, assign "General Fitness Plan". If the age is less than 18, display
//  "Not Allowed". Display the recommended plan.

// Input:
// Age = 25
// Weight = 85
// Goal = weight loss

// Output:
// Plan = Cardio Plan
let age=Number(prompt("Age = "))
let w=Number(prompt("Weight = "))
let goal=prompt("Goal= ")
if (age>=18){
    if (w>=80){
        if (goal.toLowerCase().replaceAll(" ", "")=="weightloss"){
         console.log("Plan = Cardio Plan")   
        }
        else{
             console.log("Plan = Strength Plan")   
        }
    }
    else{
        console.log("Plan = General Fitness Plan")
    }

}
else{
    console.log("Not Allowed")
}
// 5. An ATM system processes withdrawal requests. The system should take account balance,
//  withdrawal amount, and PIN status (correct or incorrect) as input. If the balance is
// greater than or equal to the withdrawal amount, then check the withdrawal limit.
// If the withdrawal amount is less than or equal to 10000, then check the PIN.
//  If the PIN is correct, display "Transaction Successful"; otherwise, display "Invalid PIN".
// If the withdrawal amount exceeds 10000, display "Limit Exceeded". If the balance is less than the
//  withdrawal amount, display "Insufficient Balance".

// Input:
// Balance = 20000
// Withdrawal Amount = 8000
// PIN = correct

// Output:
// Transaction Successful
let balance=Number(prompt("Balance = "))
let withdraw=Number(prompt("Withdrawal Amount = "))
let pin=prompt("Pin = ")
if (balance>=withdraw){
    if (withdraw<=10000){
        if (pin.toLowerCase().trim()=="correct"){
            console.log("Transaction Successful")
        }
        else{
            console.log("Invalid PIN")
        }
    }
    else{
         console.log("Limit Exceeded")
    }
}
else{
    console.log("Insufficient Balance")
}

// 6. A movie theatre calculates ticket prices based on age, show time, and day type.
//  The system should take age, show time (morning/evening), and day type (weekday/weekend) as input.
// If the age is less than 18, then check the show time. If the show time is morning, ticket price is 100; otherwise, ticket price is 150.
//  If the age is 18 or above, then check the show time. If the show time is evening,
// then check the day type. If it is weekend, ticket price is 300; otherwise, 250.
//  If the show time is not evening, ticket price is 200. Display the ticket price.

// Input:
// Age = 25
// Show Time = evening
// Day = weekend

// Output:
// Ticket Price = 300
let a=Number(prompt("Age = "))
let time=prompt("Show Time = ")
let day=prompt("Day = ")
if (a<18){
    if (time.toLowerCase().trim()=="morning"){
        console.log("Ticket Price = 100")
    }
    else{
        console.log("Ticket Price = 150")
    }
}
else{
    if (time.toLowerCase().trim()=="evening"){
        if (day.toLowerCase().trim()=="weekend"){
             console.log("Ticket Price = 300")
        }
        else{
             console.log("Ticket Price = 250")
        }
    }
    else{
         console.log("Ticket Price = 200")
    }
}

// 7. A company calculates employee bonuses based on experience,
//  performance rating, and salary. The system should take experience (in years), rating, and salary as input.
// If the experience is greater than or equal to 5, then check the rating. If the rating is greater than or equal to 4, then check the salary.
//  If the salary is less than 50000, assign a 20% bonus; otherwise, assign a 10% bonus. If the rating is less than 4, assign a 5% bonus.
//  If the experience is less than 5, no bonus is given. Display the bonus amount.

// Input:
// Experience = 6
// Rating = 4
// Salary = 40000

// Output:
// Bonus = 8000
let exp = Number(prompt("Experience = "))
let rating = Number(prompt("Rating = "))
let sal = Number(prompt("Salary = "))
let bonus=0
if (exp>=5) {
    if (rating >= 4) {
        if (sal<50000) {
            bonus=sal *0.20
        }
        else {
            bonus= sal*0.10
        }
    }
    else {
        bonus= sal *0.05
    }
}
else {
    bonus=0
}
console.log("Bonus =",bonus)

// 8. A warehouse management system needs to identify the highest stock level among six different storage units to prioritize dispatch.
//  The system should take the quantity of items stored in six units as input. It should compare all six values using nested conditions
//  and determine which unit has the maximum stock. Display the highest stock value among all six units.
// Input:
// Unit1 = 120
// Unit2 = 450
// Unit3 = 300
// Unit4 = 275
// Unit5 = 500
// Unit6 = 390
// Output:
// Highest Stock = 500


let u1 = Number(prompt("Unit 1 = "))
let u2 = Number(prompt("Unit 2 = "))
let u3 = Number(prompt("Unit 3 = "))
let u4 = Number(prompt("Unit 4 = "))
let u5 = Number(prompt("Unit 5 = "))
let u6 = Number(prompt("Unit 6 = "))

if (u1 >= u2) {
    if (u1 >= u3) {
        if (u1 >= u4) {
            if (u1 >= u5) {
                if (u1 >= u6) {
                    console.log("Highest Stock =", u1)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
        else {
            if (u4 >= u5) {
                if (u4 >= u6) {
                    console.log("Highest Stock =", u4)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
    }
    else {
        if (u3 >= u4) {
            if (u3 >= u5) {
                if (u3 >= u6) {
                    console.log("Highest Stock =", u3)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
        else {
            if (u4 >= u5) {
                if (u4 >= u6) {
                    console.log("Highest Stock =", u4)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
    }
}
else {
    if (u2 >= u3) {
        if (u2 >= u4) {
            if (u2 >= u5) {
                if (u2 >= u6) {
                    console.log("Highest Stock =", u2)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
        else {
            if (u4 >= u5) {
                if (u4 >= u6) {
                    console.log("Highest Stock =", u4)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
    }
    else {
        if (u3 >= u4) {
            if (u3 >= u5) {
                if (u3 >= u6) {
                    console.log("Highest Stock =", u3)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
        else {
            if (u4 >= u5) {
                if (u4 >= u6) {
                    console.log("Highest Stock =", u4)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
            else {
                if (u5 >= u6) {
                    console.log("Highest Stock =", u5)
                }
                else {
                    console.log("Highest Stock =", u6)
                }
            }
        }
    }
}
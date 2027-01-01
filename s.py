

# QNO 1: HTML & CSS Practical Assessment(6 marks)

# Student Registration Portal
# ============================

# A technical training institute wants to develop a Student Registration Portal using HTML5 and CSS3.

# Requirements

# 1. Home Page and Navigation Bar(1.5 marks)
# - Create a navigation bar containing Home, About Us, Courses, Contact Us, and Registration links.
# - Use CSS Flexbox to align the navigation items.
# - Apply hover effects, background colors, padding, and spacing.
# - Clicking Registration must open register.html.

# 2. Registration Form(1.5 marks)

# Create a registration form containing the following fields:

# - Full Name, Email, Password, Confirm Password, Mobile Number
# - Date of Birth, Gender (radio buttons), Profile Photo (file input)
# - Qualification (dropdown), Course (dropdown)
# - Technologies Known (checkboxes)
# - Address (textarea), Website URL, Joining Date
# - Skill Level (range input), Favorite Color (color input)
# - Terms and Conditions (checkbox)

# 3. Form Buttons and Validation (1.5)
# - Add Submit, Reset buttons.
# - Use appropriate button types.
# - Apply HTML5 validation attributes such as required, minlength, maxlength, pattern, and min wherever appropriate.

# 4. Links and Navigation
# - Add a Register Now link on the home page that opens the registration page.
# - Add a Back to Home link on the registration page.
# - Add an external link to the institute's website.

# 5. CSS Styling(1.5)
# - Create an external stylesheet named style.css.
# - Center the registration form inside a styled container.
# - Apply margins, padding, borders, rounded corners, and box shadows.
# - Style all input fields, labels, and buttons.
# - Add hover and focus effects.
# - Make the form responsive for mobile screens.

# Technical Instructions
# - Create index.html, register.html, and style.css.
# - Use HTML5 and CSS3 only.
# - Do not use JavaScript, Bootstrap, or other CSS frameworks.
# - Ensure all links and buttons work as expected.















# let employees = [
#     { id: 101, name: "Rahul", salary: 45000, department: "IT" },
#     { id: 102, name: "Priya", salary: 60000, department: "HR" },
#     { id: 103, name: "Amit", salary: 75000, department: "IT" },
#     { id: 104, name: "Neha", salary: 35000, department: "Sales" },
#     { id: 105, name: "Vikas", salary: 80000, department: "IT" }
# ];

# // 1. Using map() to get employee names
# let names = employees.map(e => e.name);
# console.log("Employee Names:", names);


# // 2. Using filter() to find salary greater than 50000
# let highSalary = employees.filter(e => e.salary > 50000);
# console.log("Salary Greater than 50000:", highSalary);


# // 3. Using find() to find employee with ID 103
# let employee = employees.find(e => e.id === 103);
# console.log("Employee with ID 103:", employee);


# // 4. Using filter() to find IT department employees
# let itEmployees = employees.filter(e => e.department === "IT");
# console.log("IT Employees:", itEmployees);


# // 5. Using map() to increase salary by 10%
# let increasedSalary = employees.map(e => ({
#     name: e.name,
#     salary: e.salary * 1.10
# }));

# console.log("Salary after 10% Increment:", increasedSalary);






# <!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>Student Registration Portal</title>
#     <link rel="stylesheet" href="style.css">
# </head>
# <body>

#     <nav>
#         <h2>Tech Institute</h2>

#         <div class="nav-links">
#             <a href="index.html">Home</a>
#             <a href="#about">About Us</a>
#             <a href="#courses">Courses</a>
#             <a href="#contact">Contact Us</a>
#             <a href="register.html">Registration</a>
#         </div>
#     </nav>

#     <section class="home">
#         <h1>Welcome to Tech Institute</h1>
#         <p>Learn Programming and Build Your Future.</p>

#         <a href="register.html" class="btn">Register Now</a>
#     </section>

#     <section id="about">
#         <h2>About Us</h2>
#         <p>We provide quality technical education to students.</p>
#     </section>

#     <section id="courses">
#         <h2>Our Courses</h2>
#         <p>Python, Java, Web Development, Data Science.</p>
#     </section>

#     <section id="contact">
#         <h2>Contact Us</h2>
#         <p>Email: info@techinstitute.com</p>
#     </section>

#     <footer>
#         <a href="https://www.google.com" target="_blank">
#             External Website
#         </a>
#     </footer>

# </body>
# </html>



# <!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>Student Registration</title>
#     <link rel="stylesheet" href="style.css">
# </head>
# <body>

#     <div class="container">

#         <h1>Student Registration Form</h1>

#         <form>

#             <label>Full Name:</label>
#             <input type="text" name="name" required minlength="3" maxlength="30">

#             <label>Email:</label>
#             <input type="email" name="email" required>

#             <label>Password:</label>
#             <input type="password" name="password" required minlength="6">

#             <label>Confirm Password:</label>
#             <input type="password" name="confirm_password" required minlength="6">

#             <label>Mobile Number:</label>
#             <input type="tel" name="mobile" pattern="[0-9]{10}" required>

#             <label>Date of Birth:</label>
#             <input type="date" name="dob" required>

#             <label>Gender:</label>
#             <div class="options">
#                 <input type="radio" name="gender" value="Male" required> Male
#                 <input type="radio" name="gender" value="Female"> Female
#                 <input type="radio" name="gender" value="Other"> Other
#             </div>

#             <label>Profile Photo:</label>
#             <input type="file" name="photo" accept="image/*">

#             <label>Qualification:</label>
#             <select name="qualification" required>
#                 <option value="">Select Qualification</option>
#                 <option>10th</option>
#                 <option>12th</option>
#                 <option>Diploma</option>
#                 <option>Graduation</option>
#             </select>

#             <label>Course:</label>
#             <select name="course" required>
#                 <option value="">Select Course</option>
#                 <option>Python</option>
#                 <option>Java</option>
#                 <option>Web Development</option>
#                 <option>Data Science</option>
#             </select>

#             <label>Technologies Known:</label>
#             <div class="options">
#                 <input type="checkbox" name="tech" value="HTML"> HTML
#                 <input type="checkbox" name="tech" value="CSS"> CSS
#                 <input type="checkbox" name="tech" value="Python"> Python
#                 <input type="checkbox" name="tech" value="Java"> Java
#             </div>

#             <label>Address:</label>
#             <textarea name="address" rows="4" required></textarea>

#             <label>Website URL:</label>
#             <input type="url" name="website">

#             <label>Joining Date:</label>
#             <input type="date" name="joining_date" required>

#             <label>Skill Level:</label>
#             <input type="range" name="skill" min="0" max="100">

#             <label>Favorite Color:</label>
#             <input type="color" name="color">

#             <div class="options">
#                 <input type="checkbox" name="terms" required>
#                 I accept Terms and Conditions
#             </div>

#             <div class="buttons">
#                 <button type="submit">Submit</button>
#                 <button type="reset">Reset</button>
#             </div>

#         </form>

#         <a href="index.html">Back to Home</a>

#     </div>

# </body>
# </html>






# * {
#     margin: 0;
#     padding: 0;
#     box-sizing: border-box;
# }

# body {
#     font-family: Arial, sans-serif;
#     background-color: #f2f4f8;
# }

# /* Navigation Bar */

# nav {
#     background-color: #222;
#     color: white;
#     padding: 20px;
#     display: flex;
#     justify-content: space-between;
#     align-items: center;
# }

# .nav-links {
#     display: flex;
#     gap: 25px;
# }

# nav a {
#     color: white;
#     text-decoration: none;
#     padding: 10px;
# }

# nav a:hover {
#     background-color: #007bff;
#     border-radius: 5px;
# }

# /* Home Page */

# .home {
#     text-align: center;
#     padding: 80px 20px;
#     background-color: #dceaff;
# }

# .home h1 {
#     margin-bottom: 15px;
# }

# .home p {
#     margin-bottom: 25px;
# }

# .btn {
#     background-color: #007bff;
#     color: white;
#     padding: 12px 25px;
#     text-decoration: none;
#     border-radius: 5px;
# }

# section {
#     padding: 30px;
#     text-align: center;
# }

# section h2 {
#     margin-bottom: 10px;
# }

# footer {
#     text-align: center;
#     padding: 20px;
# }

# /* Registration Form */

# .container {
#     width: 500px;
#     max-width: 95%;
#     margin: 30px auto;
#     background-color: white;
#     padding: 30px;
#     border-radius: 10px;
#     box-shadow: 0 0 10px gray;
# }

# .container h1 {
#     text-align: center;
#     margin-bottom: 25px;
#     color: #007bff;
# }

# label {
#     display: block;
#     margin-top: 15px;
#     margin-bottom: 5px;
#     font-weight: bold;
# }

# input, select, textarea {
#     width: 100%;
#     padding: 10px;
#     border: 1px solid #ccc;
#     border-radius: 5px;
# }

# input:focus, select:focus, textarea:focus {
#     outline: none;
#     border-color: #007bff;
#     box-shadow: 0 0 5px #007bff;
# }

# input[type="radio"],
# input[type="checkbox"] {
#     width: auto;
# }

# input[type="range"],
# input[type="color"],
# input[type="file"] {
#     padding: 5px;
# }

# .options {
#     margin-top: 10px;
#     display: flex;
#     gap: 10px;
#     flex-wrap: wrap;
#     align-items: center;
# }

# .buttons {
#     display: flex;
#     gap: 15px;
#     margin-top: 25px;
# }

# button {
#     padding: 12px;
#     width: 50%;
#     border: none;
#     border-radius: 5px;
#     background-color: #007bff;
#     color: white;
#     cursor: pointer;
# }

# button:hover {
#     background-color: #0056b3;
# }

# button[type="reset"] {
#     background-color: #dc3545;
# }

# button[type="reset"]:hover {
#     background-color: #a71d2a;
# }

# .container > a {
#     display: block;
#     text-align: center;
#     margin-top: 20px;
#     color: #007bff;
# }

# /* Responsive Design */

# @media screen and (max-width: 600px) {

#     nav {
#         flex-direction: column;
#         gap: 15px;
#     }

#     .nav-links {
#         flex-wrap: wrap;
#         justify-content: center;
#         gap: 8px;
#     }

#     .container {
#         width: 95%;
#         padding: 20px;
#     }
# }

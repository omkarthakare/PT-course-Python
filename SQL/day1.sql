create database university_db;
use university_db;

create table Department (
	dept_id int primary key,
	dept_name varchar(50) unique not  null,
	hod varchar(50)
);

create table Students (
	stu_id int primary key,
	stu_name varchar(50)  not  null,
	gender enum('Male','Female'),
    city varchar(50),
    dept_id int,
    admission_year int,
	foreign key(dept_id)
    references Department(dept_id)
);

create table Courses (
	course_id int primary key,
	course_name varchar(50) ,
	credits int check(credits between 2 and 6)
);

create table Enrollments (
	enroll_id int primary key,
	stu_id int,
    course_id int,
    marks int check(marks between 0 and 100),
	foreign key(stu_id)
    references Students(stu_id),
    foreign key(course_id)
    references Courses(course_id)
);
insert into Department values
(1,'CE','Dr Sharma'),
(2,'Civil','Dr Patil'),
(3,'DS','Dr Singh'),
(4,'IT','Dr Verma'),
(5,'AI','Dr Nair');

INSERT INTO Students (stu_id, stu_name, gender, city, dept_id, admission_year)
VALUES
(101, 'Aarav Sharma', 'Male', 'Mumbai', 1, 2022),
(102, 'Priya Patel', 'Female', 'Ahmedabad', 2, 2023),
(103, 'Rahul Verma', 'Male', 'Delhi', 3, 2021),
(104, 'Sneha Iyer', 'Female', 'Chennai', 4, 2022),
(105, 'Vikram Singh', 'Male', 'Jaipur', 5, 2020),
(106, 'Ananya Gupta', 'Female', 'Pune', 1, 2023),
(107, 'Rohan Mehta', 'Male', 'Surat', 2, 2021),
(108, 'Kavya Nair', 'Female', 'Kochi', 3, 2024),
(109, 'Arjun Reddy', 'Male', 'Hyderabad', 4, 2022),
(110, 'Meera Joshi', 'Female', 'Nagpur', 5, 2023),
(111, 'Aditya Kumar', 'Male', 'Patna', 1, 2020),
(112, 'Pooja Mishra', 'Female', 'Lucknow', 2, 2021),
(113, 'Karan Malhotra', 'Male', 'Chandigarh', 3, 2023),
(114, 'Diya Shah', 'Female', 'Vadodara', 4, 2024),
(115, 'Siddharth Rao', 'Male', 'Bengaluru', 5, 2022);

INSERT INTO Courses (course_id, course_name, credits)
VALUES
(201, 'DBMS', 4),
(202, 'Data Structures', 5),
(203, 'Operating Systems', 4),
(204, 'Computer Networks', 3),
(205, 'Artificial Intelligence', 5);

INSERT INTO Enrollments (enroll_id, stu_id, course_id, marks)
VALUES
(1, 101, 201, 85),
(2, 102, 202, 78),
(3, 103, 203, 92),
(4, 104, 204, 88),
(5, 105, 205, 75),
(6, 106, 201, 81),
(7, 107, 202, 89),
(8, 108, 203, 95);

-- 

-- 

INSERT INTO Department (dept_id, dept_name, hod)
VALUES
(6, 'Mechanical', 'Dr Kulkarni'),
(7, 'Electrical', 'Dr Joshi'),
(8, 'Electronics', 'Dr Deshmukh'),
(9, 'Chemical', 'Dr Rao'),
(10, 'Aerospace', 'Dr Mehta'),
(11, 'Biotechnology', 'Dr Kapoor'),
(12, 'Information Science', 'Dr Shah'),
(13, 'Robotics', 'Dr Chavan'),
(14, 'Cyber Security', 'Dr Bhosale'),
(15, 'Environmental', 'Dr Jadhav');

INSERT INTO Courses (course_id, course_name, credits)
VALUES
(206, 'Software Engineering', 4),
(207, 'Web Technology', 4),
(208, 'Database Management', 5),
(209, 'Cloud Computing', 4),
(210, 'Cyber Security', 5),
(211, 'Machine Learning', 5),
(212, 'Computer Graphics', 3),
(213, 'Mobile Computing', 4),
(214, 'Distributed Systems', 5),
(215, 'Internet of Things', 3);

INSERT INTO Enrollments (enroll_id, stu_id, course_id, marks)
VALUES
(9, 109, 206, 84),
(10, 110, 207, 91),
(11, 111, 208, 76),
(12, 112, 209, 88),
(13, 113, 210, 93),
(14, 114, 211, 86),
(15, 115, 212, 79);

SELECT * FROM Department;
SELECT * FROM Students;
SELECT * FROM Courses;
SELECT * FROM Enrollments;


SELECT * FROM Students where stu_name='Aarav Sharma';

UPDATE Students
SET city = 'Thane'
WHERE stu_id = 101;

UPDATE Students
SET admission_year=2024
WHERE stu_id = 103;

select * from Students where admission_year=2021;
select * from Students where city='Thane';

SELECT * FROM Students where stu_name like 'K%';

select stu_name  from Students where gender='Female';
select count(*)  from Students where gender='Female';
select stu_name  from Students where gender='Female' and city='Nagpur';

select * from Students order by stu_name;
select * from Students order by stu_name desc;
SELECT * FROM Enrollments order by marks;

select max(marks) from Enrollments;
select avg(marks) from Enrollments;

#group by
select dept_id,
count(*) as Total_students
 from Students 
 group by dept_id;
 
 select stu_id, dept_id from Students;
 
select course_id,
avg(Marks)
from Enrollments 
group by course_id;

SELECT city,
       COUNT(*) AS Total_students
FROM Students
GROUP BY city;

#Having Clause
select dept_id,
count(*) as Total_students
from Students 
group by dept_id
having count(*) >0;

select course_id,
avg(Marks)
from Enrollments 
group by course_id
having avg(Marks)>80;

delete from Students where stu_id=103;
#1st delete from enroll and other child table then student paraent

#subquery

SELECT *
FROM Students
WHERE city = (
    SELECT city
    FROM Students
    WHERE stu_name = 'Aarav Sharma'
);

    
SELECT * from
 Enrollments
WHERE Marks = (
    SELECT max(Marks)
    FROM Enrollments
);

#JOINS 
select s.stu_name,
       d.dept_name
from Students s
inner join Department d
on s.dept_id = d.dept_id;

select s.stu_name,
       d.dept_name
from Students s
left join Department d
on s.dept_id = d.dept_id;

select s.stu_name,
       d.dept_name
from Students s
right join Department d
on s.dept_id = d.dept_id;

select s.stu_name,
	   c.course_name,
       e.Marks
from Students s
join Enrollments e
on s.stu_id= e.stu_id
join Courses c
on c.course_id = e.course_id;

call GetAllStudents;

call getstudentsbydeptid(1);
call getstudentsbydeptid(2);
call getstudentsbydeptid(3);













 


 
 































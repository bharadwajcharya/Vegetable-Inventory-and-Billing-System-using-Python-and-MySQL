create database miniproject;
use miniproject;
create table owner(vegetables varchar(50) ,quantity decimal(10,2),cost decimal(10,2),price int);
select *from owner;
desc owner;
insert into owner values("onions",70,30,40),
("tomatos",20.6,20,30),
("brinjal",15,17,25),
("potatoes",30,12,20),
("carrots",25.5,30,50);
select vegetables from owner;
select vegetables,quantity from owner where quantity>20;
create table users(uvegetables varchar(50),uquantity decimal(10,2),ucost decimal(10,2),uprice int);
select * from users;
show tables;
desc users;
drop table users;
delete from 
delete from users where uprice=250;
select vegetables,quantity from  owner where vegetables="onion" ;
update owner set quantity=10 where vegetables="onion";
select *from userdeatils;
alter table users add profit int;
ALTER TABLE users
MODIFY profit INT;
alter table users drop ucost;
create table userdeatils (cxname varchar(50), cxmobile bigint);
set sql_safe_updates=0;
drop table userdeatils;
use django25;
create table admin(adminid int auto_increment primary key,username varchar(50) unique not null,password varchar(50) not null);
insert into admin(username,password) values('admin','admin12'),('manager','hotel@13');
select * from admin;
desc admin;
create table users(userid int auto_increment primary key,name varchar(50) not null,
mobile varchar(20) unique not null,email varchar(50) unique not null);
commit;
set autocommit=o;
alter table users add constraint chk_email check(email regexp '[a-z]+[0-9]*@[a-z]+\.com');
insert into users(name,mobile,email) values('Raju','9876543210','raju@gmail.com'),('Chandana','8967452316','chandu12@gmail.com'),
('Rekha','9568742314','rekha34@gmail.com');
select * from users;
desc users;
create table room(roomid int auto_increment primary key,roomno varchar(10) unique not null,roomtype varchar(30) not null,
price decimal(10,2) not null,status varchar(20) not null);
select * from room;
desc room;
insert into room values(1,'101','single',1500,'available'),(2,'102','double',2500,'available'),
(3,'103','deluxe',4000,'available'),(4,'201','single',1500,'available'),(5,'202','suite',7000,'available');
create table bookings(bookingid int auto_increment primary key,userid int,roomid int,
checkin date not null,checkout date not null,bookingdate time);
select * from bookings;
desc bookings;
alter table bookings add constraint fk_userid foreign key(userid) references users(userid);
alter table bookings add constraint fk_roomid foreign key(roomid) references room(roomid);
alter table bookings add constraint chk_checkdates check(checkout > checkin);
alter table room modify status enum('available','notavailable')default 'available';
alter table room modify status varchar(20) not null;
alter table bookings modify bookingdate timestamp default current_timestamp;
alter table room modify status varchar(20) not null default 'available';
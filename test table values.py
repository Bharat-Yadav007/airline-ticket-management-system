# Some values to enter for testing

INSERT INTO users
(name,phone_number,email,password,address,passport_number)
VALUES
('Amit',1000000001,'amit@gmail.com','amit1','H.no.:- 1, Indra Colony,Gurugram','ABCD1'),
('Shilpa',1000000002,'shilpa@gmail.com','shilpa2','H.no.:- 2, Indra Colony,Gurugram','ABCD2'),
('Aman',1000000003,'aman@gmail.com','amam3','H.no.:- 3, Indra Colony,Gurugram','ABCD3'),
('Manoj',1000000004,'manoj@gmail.com','manoj4','H.no.:- 4, Indra Colony,Gurugram','ABCD4'),
('Ali',1000000005,'ali@gmail.com','ali5','H.no.:- 5, Indra Colony,Gurugram','ABCD5');

INSERT INTO flights
(origin_airport,destination_airport,departure_date,arrival_date,airline,airplane_model,price,available_seats)
VALUES
('Delhi','Mumbai','2023-12-31','2024-01-01','Spice Jet','Boing SJ-23',20000,100),
('London','Mumbai','2023-12-24','2023-12-26','Spice Jet','Boing RI-48',35000,150),
('Mumbai','London','2023-12-06','2023-12-08','Indigo','Boing LF-56',30000,200),
('Delhi','London','2023-12-07','2023-12-09','Jet Airways','Boing SJ-23',15000,100),
('Jaipur','Mumbai','2023-12-01','2023-12-02','Indigo','Boing RI-48',30000,150),
('Delhi','Jaipur','2023-12-09','2023-12-10','Spice Jet','Boing LF-56',25000,200),
('London','Mumbai','2023-12-30','2024-01-01','Indigo','Boing SJ-23',15000,100),
('Jaipur','London','2023-12-19','2023-12-21','Jet Airways','Boing LF-56',30000,200),
('Delhi','Mumbai','2023-12-02','2023-12-02','Indigo','Boing RI-48',30000,150),
('Mumbai','Jaipur','2023-12-17','2023-12-18','Spice Jet','Boing LF-56',20000,200);

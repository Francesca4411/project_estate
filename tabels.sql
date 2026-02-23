CREATE TABLE users (
    id serial PRIMARY KEY,
    first_name VARCHAR(255),
	last_name VARCHAR(255),
    email VARCHAR(255)
    --status enum('Buyer', 'Seller', 'Both', 'Agent')
);
ALTER TABLE users
ADD COLUMN status varchar(50);
ALTER TABLE users
ADD COLUMN password1 varchar(50);

INSERT INTO users (id, first_name, last_name, email, status, password1)
VALUES
    ('1', 'Jane', 'Smith', 'jane.smith@example.com', 'visitor', 'p@ssw@rd'),
	('2', 'Sarah', 'Taylor', 'sarah.taylor@example.com', 'admin', '12345'),
	('3', 'David', 'Lee', 'david.lee@example.com', 'visitor', 'hbdvjbk'),
	('4', 'Bob', 'Harris', 'bob.harris@example.com', 'visitor', 'bobharris09'),
	('5', 'Alice', 'Martinez', 'alice.martinez@example.com', 'visitor', 'qqqqqq123')

select * from users

-----------------------------------------------------------
	
CREATE TABLE estates (
    id serial PRIMARY KEY,
    city VARCHAR(255),
    m2 INT,
    price DECIMAL(10, 2),
    type VARCHAR(50),
	--nr_rooms INT,
	status varchar(50)
);
ALTER TABLE estates
ADD COLUMN description varchar(255);
ALTER TABLE estates
ADD COLUMN name varchar(255);
ALTER TABLE estates
DROP COLUMN nr_rooms;
--(id, city, m2, price, type, status, description, name)
INSERT INTO estates 
VALUES
('Cluj-Napoca', '100', '15000.00', 'Apartament', 'For Sale','3 rooms, 1 bathroom, on the 5th floor, no parking lot ', 'Terra Nova Apartaments'),
('Bucuresti', '200', '100000.00', 'House', 'For Sale', '4 rooms, 3 bathrooms, big kitchen', 'Family Home'),
('Cluj-Napoca', '78', '720.00', 'Apartament', 'For Rent','3 rooms, 1 bathroom, with one parking lot, on the 3rd floor', 'Pine Apartaments'),
('Brasov', '67', '450.00', 'Apartament', 'For Rent','2 rooms, spacious living-room, with two parking lots, on the 7th floor, great view', 'Greenpoint Rentals'),
('Sibiu', '199', '80000.00', 'House', 'For Sale', '5 rooms, 2 bathrooms, spacious backyard', 'Tiffany Home')

select * from estates

DELETE FROM estates WHERE id is not NULL;
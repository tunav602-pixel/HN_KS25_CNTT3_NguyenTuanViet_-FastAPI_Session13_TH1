CREATE DATABASE IF NOT EXISTS dishing;
Use dishing;

DROP TABLE IF EXISTS menu_items;
CREATE TABLE menu_items(
	id INT AUTO_INCREMENT PRIMARY KEY,
    dish_code VARCHAR(50) NOT NULL ,
    dish_name VARCHAR(100) NOT NULL,
    calorie_count INT NOT NULL,
    price FLOAT NOT NULL,
    status VARCHAR(30) DEFAULT('AVAILABLE') NOT NULL
);



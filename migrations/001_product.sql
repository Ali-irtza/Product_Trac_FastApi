-- Initial schema generated from database_model.py for a new PostgreSQL database.
CREATE TABLE product (
	id SERIAL NOT NULL, 
	name VARCHAR(200) NOT NULL, 
	price FLOAT NOT NULL, 
	quantity INTEGER NOT NULL, 
	description VARCHAR(2000) NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT product_nonnegative_price CHECK (price >= 0), 
	CONSTRAINT product_nonnegative_quantity CHECK (quantity >= 0)
);
CREATE INDEX ix_product_id ON product (id);

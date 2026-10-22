/*
The flight_game database contains five tables.
The airport and country tables were taken from the previous database course.
*/

CREATE DATABASE IF NOT EXISTS flight_game;
USE flight_game;


CREATE TABLE country (
    iso_country varchar(40) NOT NULL,
    name varchar(40) DEFAULT NULL,
    continent varchar(40) DEFAULT NULL,
    wikipedia_link varchar(40) DEFAULT NULL,
    keywords varchar(40) DEFAULT NULL,
    PRIMARY KEY (iso_country)
);


CREATE TABLE airport (
    id int NOT NULL,
    ident varchar(40) NOT NULL,
    type varchar(40) DEFAULT NULL,
    name varchar(40) DEFAULT NULL,
    latitude_deg double DEFAULT NULL,
    longitude_deg double DEFAULT NULL,
    elevation_ft int DEFAULT NULL,
    continent varchar(40) DEFAULT NULL,
    iso_country varchar(40) DEFAULT NULL,
    iso_region varchar(40) DEFAULT NULL,
    municipality varchar(40) DEFAULT NULL,
    scheduled_service varchar(40) DEFAULT NULL,
    gps_code varchar(40) DEFAULT NULL,
    iata_code varchar(40) DEFAULT NULL,
    local_code varchar(40) DEFAULT NULL,
    home_link varchar(40) DEFAULT NULL,
    wikipedia_link varchar(40) DEFAULT NULL,
    keywords varchar(40) DEFAULT NULL,
    PRIMARY KEY (ident),
    KEY iso_country (iso_country),
    CONSTRAINT airport_ibfk_1
        FOREIGN KEY (iso_country) REFERENCES country (iso_country)
);


-- Stores information about players' current games.
CREATE TABLE game (
    id int NOT NULL AUTO_INCREMENT,
    player_name varchar(40) NOT NULL,
    current_airport varchar(40) NOT NULL,
    battery int NOT NULL,
    score int NOT NULL,
    PRIMARY KEY (id)
);


-- Stores the airports available in a specific game
-- and tracks whether each airport has been visited.
CREATE TABLE ports (
    id int NOT NULL AUTO_INCREMENT,
    game_id int NOT NULL,
    airport_ident varchar(40) NOT NULL,
    visited tinyint(1),
    PRIMARY KEY (id),
    KEY game_id (game_id),
    KEY airport_ident (airport_ident),
    CONSTRAINT ports_ibfk_1
        FOREIGN KEY (game_id) REFERENCES game (id),
    CONSTRAINT ports_ibfk_2
        FOREIGN KEY (airport_ident) REFERENCES airport (ident)
);
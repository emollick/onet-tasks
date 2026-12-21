--
-- PostgreSQL database dump
--
-- Database: ltcapp      Schema: core (subset)
-- Taken 2026-11-10 06:15 from ltcapp prod, server 16.4
-- Contents: core.site (all), core.product (motor fuels and DEF), core.employee (fleet
-- sales and pricing desk), core.customer (customer_type_code = 'FLT' only)
--

SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;

CREATE SCHEMA core;
COMMENT ON SCHEMA core IS 'Enterprise reference data. Owned by Data Architecture. Read-only to applications.';

CREATE TABLE core.site (
    site_id        bigint       NOT NULL,
    site_no        smallint     NOT NULL,
    site_name      varchar(60)  NOT NULL,
    city           varchar(40)  NOT NULL,
    state_code     char(2)      NOT NULL,
    highway        varchar(10),
    ownership_code char(1)      NOT NULL,
    opened_date    date         NOT NULL,
    closed_date    date,
    CONSTRAINT site_ownership_ck CHECK (ownership_code IN ('C','F'))
);
COMMENT ON TABLE core.site IS 'One row per travel center, open or closed.';
COMMENT ON COLUMN core.site.site_no IS 'Store number used on signs, invoices and the POS.';
COMMENT ON COLUMN core.site.ownership_code IS 'C = company store, F = franchise.';
COMMENT ON COLUMN core.site.closed_date IS 'Last day of business. Null while open.';

CREATE TABLE core.product (
    product_id         bigint       NOT NULL,
    product_code       varchar(8)   NOT NULL,
    product_name       varchar(60)  NOT NULL,
    product_class_code varchar(10)  NOT NULL
);
COMMENT ON TABLE core.product IS 'One row per product sold at the pump.';

CREATE TABLE core.employee (
    employee_id bigint       NOT NULL,
    employee_no char(6)      NOT NULL,
    first_name  varchar(40)  NOT NULL,
    last_name   varchar(40)  NOT NULL,
    job_title   varchar(60)
);
COMMENT ON TABLE core.employee IS 'One row per employee, from the nightly HR feed.';

CREATE TABLE core.customer (
    customer_id        bigint       NOT NULL,
    customer_no        char(6)      NOT NULL,
    customer_name      varchar(80)  NOT NULL,
    customer_type_code char(3)      NOT NULL,
    parent_customer_id bigint,
    city               varchar(40),
    state_code         char(2),
    opened_date        date         NOT NULL,
    closed_date        date
);
COMMENT ON TABLE core.customer IS 'One row per billed customer account.';
COMMENT ON COLUMN core.customer.customer_no IS 'Account number, zero-filled to six.';
COMMENT ON COLUMN core.customer.parent_customer_id IS 'Account this one rolls up to. One level only: a parent never has a parent.';
COMMENT ON COLUMN core.customer.closed_date IS 'Last day the account could buy. Null while open.';

INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1005, 101, 'Lodgepole Travel Center Sidney', 'Sidney', 'NE', 'I-80', 'C', '1968-05-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1007, 102, 'Lodgepole Travel Center Ogallala', 'Ogallala', 'NE', 'I-80', 'C', '1969-10-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1010, 103, 'Lodgepole Travel Center Kimball', 'Kimball', 'NE', 'I-80', 'C', '1970-10-20', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1013, 104, 'Lodgepole Travel Center Scottsbluff', 'Scottsbluff', 'NE', 'US-26', 'C', '1971-10-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1017, 105, 'Lodgepole Travel Center North Platte', 'North Platte', 'NE', 'I-80', 'C', '1972-07-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1019, 106, 'Lodgepole Travel Center Cheyenne', 'Cheyenne', 'WY', 'I-80', 'C', '1973-04-15', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1022, 107, 'Lodgepole Travel Center Sterling', 'Sterling', 'CO', 'I-76', 'C', '1974-01-07', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1025, 108, 'Lodgepole Travel Center Alliance', 'Alliance', 'NE', 'US-385', 'C', '1974-09-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1029, 109, 'Lodgepole Travel Center Kearney', 'Kearney', 'NE', 'I-80', 'C', '1975-05-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1031, 110, 'Lodgepole Travel Center Torrington', 'Torrington', 'WY', 'US-26', 'C', '1976-01-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1034, 111, 'Lodgepole Travel Center Oak Grove', 'Oak Grove', 'MO', 'I-70', 'C', '1976-08-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1037, 112, 'Lodgepole Travel Center Hudson', 'Hudson', 'CO', 'I-76', 'C', '1977-04-13', '2026-10-15');
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1041, 113, 'Lodgepole Travel Center Wamsutter', 'Wamsutter', 'WY', 'I-80', 'C', '1977-11-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1043, 114, 'Lodgepole Travel Center Kingdom City', 'Kingdom City', 'MO', 'I-70', 'C', '1978-06-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1046, 115, 'Lodgepole Travel Center Rawlins', 'Rawlins', 'WY', 'I-80', 'C', '1979-01-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1049, 116, 'Lodgepole Travel Center Murdo', 'Murdo', 'SD', 'I-90', 'F', '1979-07-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1053, 118, 'Lodgepole Travel Center Onawa', 'Onawa', 'IA', 'I-29', 'F', '1980-01-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1055, 119, 'Lodgepole Travel Center Tonkawa', 'Tonkawa', 'OK', 'I-35', 'C', '1980-09-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1058, 120, 'Lodgepole Travel Center Goodland', 'Goodland', 'KS', 'I-70', 'C', '1981-03-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1061, 121, 'Lodgepole Travel Center Abilene', 'Abilene', 'KS', 'I-70', 'C', '1981-09-20', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1065, 122, 'Lodgepole Travel Center Mound City', 'Mound City', 'MO', 'I-29', 'C', '1982-04-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1067, 123, 'Lodgepole Travel Center Hardin', 'Hardin', 'MT', 'I-90', 'C', '1982-10-05', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1070, 124, 'Lodgepole Travel Center Salina', 'Salina', 'UT', 'I-70', 'C', '1983-04-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1073, 125, 'Lodgepole Travel Center Williamsburg', 'Williamsburg', 'IA', 'I-80', 'C', '1983-10-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1077, 126, 'Lodgepole Travel Center Miles City', 'Miles City', 'MT', 'I-94', 'C', '1984-03-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1079, 127, 'Lodgepole Travel Center Mitchell', 'Mitchell', 'SD', 'I-90', 'C', '1984-09-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1082, 128, 'Lodgepole Travel Center Evanston', 'Evanston', 'WY', 'I-80', 'C', '1985-03-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1085, 129, 'Lodgepole Travel Center Douglas', 'Douglas', 'WY', 'I-25', 'C', '1985-10-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1089, 130, 'Lodgepole Travel Center Lusk', 'Lusk', 'WY', 'US-85', 'C', '1986-03-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1091, 131, 'Lodgepole Travel Center Hays', 'Hays', 'KS', 'I-70', 'C', '1986-09-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1094, 132, 'Lodgepole Travel Center Grand Junction', 'Grand Junction', 'CO', 'I-70', 'C', '1987-02-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1097, 134, 'Lodgepole Travel Center Green River', 'Green River', 'UT', 'I-70', 'C', '1987-09-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1101, 135, 'Lodgepole Travel Center Rapid City', 'Rapid City', 'SD', 'I-90', 'C', '1988-02-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1103, 136, 'Lodgepole Travel Center O''Neill', 'O''Neill', 'NE', 'US-20', 'C', '1988-08-10', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1106, 137, 'Lodgepole Travel Center Billings', 'Billings', 'MT', 'I-90', 'C', '1989-01-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1109, 139, 'Lodgepole Travel Center Cozad', 'Cozad', 'NE', 'I-80', 'C', '1989-06-08', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1113, 140, 'Lodgepole Travel Center WaKeeney', 'WaKeeney', 'KS', 'I-70', 'C', '1989-12-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1115, 141, 'Lodgepole Travel Center Sioux City', 'Sioux City', 'IA', 'I-29', 'C', '1990-05-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1118, 142, 'Lodgepole Travel Center Missouri Valley', 'Missouri Valley', 'IA', 'I-29', 'C', '1990-11-13', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1121, 143, 'Lodgepole Travel Center Gretna', 'Gretna', 'NE', 'I-80', 'C', '1991-03-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1125, 144, 'Lodgepole Travel Center Chamberlain', 'Chamberlain', 'SD', 'I-90', 'C', '1991-09-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1127, 145, 'Lodgepole Travel Center Paxton', 'Paxton', 'NE', 'I-80', 'C', '1992-03-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1130, 146, 'Lodgepole Travel Center Rock Port', 'Rock Port', 'MO', 'I-29', 'C', '1992-07-12', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1133, 149, 'Lodgepole Travel Center Sheridan', 'Sheridan', 'WY', 'I-90', 'C', '1993-01-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1137, 150, 'Lodgepole Travel Center Newton', 'Newton', 'IA', 'I-80', 'C', '1993-05-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1139, 151, 'Lodgepole Travel Center Pine Bluffs', 'Pine Bluffs', 'WY', 'I-80', 'C', '1993-11-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1142, 152, 'Lodgepole Travel Center Joplin', 'Joplin', 'MO', 'I-44', 'C', '1994-04-12', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1145, 153, 'Lodgepole Travel Center Aurora', 'Aurora', 'NE', 'I-80', 'C', '1994-09-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1149, 154, 'Lodgepole Travel Center Gothenburg', 'Gothenburg', 'NE', 'I-80', 'C', '1995-02-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1151, 155, 'Lodgepole Travel Center Columbus', 'Columbus', 'NE', 'US-81', 'C', '1995-06-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1154, 156, 'Lodgepole Travel Center Stuart', 'Stuart', 'IA', 'I-80', 'C', '1995-11-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1157, 157, 'Lodgepole Travel Center Wheatland', 'Wheatland', 'WY', 'I-25', 'C', '1996-05-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1161, 158, 'Lodgepole Travel Center Norfolk', 'Norfolk', 'NE', 'US-81', 'C', '1996-10-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1163, 159, 'Lodgepole Travel Center Emporia', 'Emporia', 'KS', 'I-35', 'C', '1997-03-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1166, 160, 'Lodgepole Travel Center South Sioux City', 'South Sioux City', 'NE', 'US-77', 'C', '1997-08-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1169, 161, 'Lodgepole Travel Center Newton', 'Newton', 'KS', 'I-135', 'C', '1997-12-10', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1173, 162, 'Lodgepole Travel Center Fountain', 'Fountain', 'CO', 'I-25', 'C', '1998-05-13', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1175, 163, 'Lodgepole Travel Center St. Joseph', 'St. Joseph', 'MO', 'I-29', 'C', '1998-09-29', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1178, 166, 'Lodgepole Travel Center Ames', 'Ames', 'IA', 'I-35', 'C', '1999-03-10', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1181, 167, 'Lodgepole Travel Center Lincoln', 'Lincoln', 'NE', 'I-80', 'C', '1999-07-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1185, 168, 'Lodgepole Travel Center Ottawa', 'Ottawa', 'KS', 'I-35', 'C', '1999-12-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1187, 170, 'Lodgepole Travel Center Casper', 'Casper', 'WY', 'I-25', 'C', '2000-04-29', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1190, 171, 'Lodgepole Travel Center Gillette', 'Gillette', 'WY', 'I-90', 'C', '2000-10-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1193, 172, 'Lodgepole Travel Center Limon', 'Limon', 'CO', 'I-70', 'C', '2001-02-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1197, 173, 'Lodgepole Travel Center Omaha', 'Omaha', 'NE', 'I-80', 'C', '2001-07-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1199, 175, 'Lodgepole Travel Center Russell', 'Russell', 'KS', 'I-70', 'C', '2001-11-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1202, 176, 'Lodgepole Travel Center Valentine', 'Valentine', 'NE', 'US-20', 'F', '2002-05-05', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1205, 178, 'Lodgepole Travel Center El Reno', 'El Reno', 'OK', 'I-40', 'C', '2002-09-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1209, 179, 'Lodgepole Travel Center Chadron', 'Chadron', 'NE', 'US-20', 'C', '2003-01-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1211, 180, 'Lodgepole Travel Center Altoona', 'Altoona', 'IA', 'I-80', 'C', '2003-07-02', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1214, 181, 'Lodgepole Travel Center Greenwood', 'Greenwood', 'NE', 'I-80', 'C', '2003-10-22', '2026-08-31');
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1217, 182, 'Lodgepole Travel Center Clinton', 'Clinton', 'OK', 'I-40', 'C', '2004-04-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1221, 183, 'Lodgepole Travel Center Lexington', 'Lexington', 'NE', 'I-80', 'C', '2004-08-05', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1223, 184, 'Lodgepole Travel Center Wellington', 'Wellington', 'CO', 'I-25', 'C', '2004-12-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1226, 187, 'Lodgepole Travel Center Boonville', 'Boonville', 'MO', 'I-70', 'C', '2005-04-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1229, 188, 'Lodgepole Travel Center Davenport', 'Davenport', 'IA', 'I-80', 'C', '2005-10-02', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1233, 189, 'Lodgepole Travel Center Sundance', 'Sundance', 'WY', 'I-90', 'C', '2006-02-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1235, 190, 'Lodgepole Travel Center Burlington', 'Burlington', 'CO', 'I-70', 'C', '2006-07-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1238, 191, 'Lodgepole Travel Center Springfield', 'Springfield', 'MO', 'I-44', 'C', '2006-11-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1241, 192, 'Lodgepole Travel Center Belgrade', 'Belgrade', 'MT', 'I-90', 'C', '2007-03-15', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1245, 193, 'Lodgepole Travel Center Butte', 'Butte', 'MT', 'I-90', 'C', '2007-08-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1247, 194, 'Lodgepole Travel Center Rifle', 'Rifle', 'CO', 'I-70', 'C', '2007-12-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1250, 195, 'Lodgepole Travel Center Green River', 'Green River', 'WY', 'I-80', 'C', '2008-05-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1253, 196, 'Lodgepole Travel Center Garden City', 'Garden City', 'KS', 'US-83', 'C', '2008-09-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1257, 197, 'Lodgepole Travel Center Guymon', 'Guymon', 'OK', 'US-54', 'C', '2009-01-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1259, 198, 'Lodgepole Travel Center Pueblo', 'Pueblo', 'CO', 'I-25', 'C', '2009-06-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1262, 200, 'Lodgepole Travel Center Laramie', 'Laramie', 'WY', 'I-80', 'C', '2009-10-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1265, 202, 'Lodgepole Travel Center Wichita', 'Wichita', 'KS', 'I-35', 'C', '2010-02-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1269, 204, 'Lodgepole Travel Center Beaver', 'Beaver', 'UT', 'I-15', 'C', '2010-06-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1271, 205, 'Lodgepole Travel Center Loveland', 'Loveland', 'CO', 'I-25', 'C', '2010-11-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1274, 207, 'Lodgepole Travel Center Spearfish', 'Spearfish', 'SD', 'I-90', 'C', '2011-03-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1277, 209, 'Lodgepole Travel Center Walsenburg', 'Walsenburg', 'CO', 'I-25', 'C', '2011-07-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1281, 210, 'Lodgepole Travel Center Rock Springs', 'Rock Springs', 'WY', 'I-80', 'C', '2011-11-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1283, 211, 'Lodgepole Travel Center Salt Lake City', 'Salt Lake City', 'UT', 'I-80', 'C', '2012-04-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1286, 212, 'Lodgepole Travel Center Wheat Ridge', 'Wheat Ridge', 'CO', 'I-70', 'C', '2012-07-31', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1289, 213, 'Lodgepole Travel Center Pratt', 'Pratt', 'KS', 'US-54', 'F', '2012-12-08', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1293, 214, 'Lodgepole Travel Center Clear Lake', 'Clear Lake', 'IA', 'I-35', 'C', '2013-04-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1295, 215, 'Lodgepole Travel Center Junction City', 'Junction City', 'KS', 'I-70', 'C', '2013-08-31', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1298, 216, 'Lodgepole Travel Center Sayre', 'Sayre', 'OK', 'I-40', 'F', '2014-01-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1301, 217, 'Lodgepole Travel Center Trinidad', 'Trinidad', 'CO', 'I-25', 'C', '2014-05-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1305, 218, 'Lodgepole Travel Center Buffalo', 'Buffalo', 'WY', 'I-25', 'C', '2014-10-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1307, 220, 'Lodgepole Travel Center Grand Island', 'Grand Island', 'NE', 'I-80', 'C', '2015-02-07', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1310, 221, 'Lodgepole Travel Center Hastings', 'Hastings', 'NE', 'US-281', 'C', '2015-06-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1313, 222, 'Lodgepole Travel Center Dodge City', 'Dodge City', 'KS', 'US-50', 'C', '2015-10-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1317, 223, 'Lodgepole Travel Center Osceola', 'Osceola', 'IA', 'I-35', 'F', '2016-01-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1319, 224, 'Lodgepole Travel Center Topeka', 'Topeka', 'KS', 'I-70', 'C', '2016-06-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1322, 225, 'Lodgepole Travel Center Nephi', 'Nephi', 'UT', 'I-15', 'F', '2016-10-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1325, 227, 'Lodgepole Travel Center Sioux Falls', 'Sioux Falls', 'SD', 'I-90', 'C', '2017-03-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1329, 228, 'Lodgepole Travel Center Big Springs', 'Big Springs', 'NE', 'I-80', 'C', '2017-06-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1331, 231, 'Lodgepole Travel Center Commerce City', 'Commerce City', 'CO', 'I-25', 'C', '2017-10-15', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1334, 232, 'Lodgepole Travel Center Avoca', 'Avoca', 'IA', 'I-80', 'C', '2018-02-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1337, 233, 'Lodgepole Travel Center Holdrege', 'Holdrege', 'NE', 'US-6', 'F', '2018-06-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1341, 234, 'Lodgepole Travel Center McPherson', 'McPherson', 'KS', 'I-135', 'C', '2018-10-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1343, 235, 'Lodgepole Travel Center Oakley', 'Oakley', 'KS', 'I-70', 'C', '2019-03-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1346, 236, 'Lodgepole Travel Center York', 'York', 'NE', 'I-80', 'C', '2019-06-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1349, 237, 'Lodgepole Travel Center Julesburg', 'Julesburg', 'CO', 'I-76', 'C', '2019-11-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1353, 238, 'Lodgepole Travel Center Fort Morgan', 'Fort Morgan', 'CO', 'I-76', 'C', '2020-03-19', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1355, 239, 'Lodgepole Travel Center Liberal', 'Liberal', 'KS', 'US-83', 'C', '2020-07-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1358, 240, 'Lodgepole Travel Center Moorcroft', 'Moorcroft', 'WY', 'I-90', 'C', '2020-11-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1361, 241, 'Lodgepole Travel Center Glendive', 'Glendive', 'MT', 'I-94', 'F', '2021-02-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1365, 242, 'Lodgepole Travel Center McCook', 'McCook', 'NE', 'US-83', 'C', '2021-07-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1367, 243, 'Lodgepole Travel Center Bridgeport', 'Bridgeport', 'NE', 'US-385', 'C', '2021-11-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1370, 244, 'Lodgepole Travel Center Wall', 'Wall', 'SD', 'I-90', 'C', '2022-03-12', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1373, 245, 'Lodgepole Travel Center Brookings', 'Brookings', 'SD', 'I-29', 'C', '2022-07-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1377, 246, 'Lodgepole Travel Center Colby', 'Colby', 'KS', 'I-70', 'C', '2022-11-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1379, 248, 'Lodgepole Travel Center Salina', 'Salina', 'KS', 'I-70', 'C', '2023-03-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1382, 249, 'Lodgepole Travel Center Grinnell', 'Grinnell', 'IA', 'I-80', 'C', '2023-07-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1385, 250, 'Lodgepole Travel Center Fruita', 'Fruita', 'CO', 'I-70', 'C', '2023-11-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1389, 251, 'Lodgepole Travel Center Castle Rock', 'Castle Rock', 'CO', 'I-25', 'C', '2024-02-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1391, 252, 'Lodgepole Travel Center Adair', 'Adair', 'IA', 'I-80', 'C', '2024-06-13', '2024-09-30');
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1394, 253, 'Lodgepole Travel Center Council Bluffs', 'Council Bluffs', 'IA', 'I-80', 'C', '2024-10-28', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1397, 254, 'Lodgepole Travel Center Watertown', 'Watertown', 'SD', 'I-29', 'C', '2025-02-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1401, 255, 'Lodgepole Travel Center Lamar', 'Lamar', 'CO', 'US-287', 'C', '2026-03-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1403, 256, 'Lodgepole Travel Center Glenrock', 'Glenrock', 'WY', 'I-25', 'C', '2026-07-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1406, 257, 'Lodgepole Travel Center Brush', 'Brush', 'CO', 'I-76', 'C', '2026-09-14', NULL);

INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (11, 'ULSD2', 'Diesel No. 2, ultra-low sulfur', 'DIESEL');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (12, 'ULSDR', 'Diesel No. 2, dyed (reefer)', 'DIESEL');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (13, 'ULSDW', 'Diesel, winter blend', 'DIESEL');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (21, 'DEFB', 'Diesel exhaust fluid, bulk at pump', 'DEF');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (31, 'UNL87', 'Unleaded regular, 87 octane', 'GASOLINE');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (32, 'UNL91', 'Unleaded premium, 91 octane', 'GASOLINE');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (33, 'E15', 'Unleaded E15, 88 octane', 'GASOLINE');

INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2207, '004418', 'Julie', 'Pierce', 'Director, Fleet Sales');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2291, '005102', 'Beverly', 'Reynolds', 'Manager, Fleet Pricing Desk');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2345, '006377', 'Jacob', 'Miller', 'Fleet Account Executive');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2388, '007015', 'Sophia', 'Ward', 'Fleet Account Executive');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2519, '009248', 'Alejandra', 'Allen', 'Fleet Account Executive');

INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50021, '004330', 'Platte Bend Refrigerated Inc', 'FLT', NULL, 'Lexington', 'NE', '2012-02-29', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50026, '004423', 'Pumpkin Creek Livestock Hauling LLC', 'FLT', NULL, 'Bridgeport', 'NE', '2012-05-02', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50031, '004730', 'Dismal River Transport Co', 'FLT', NULL, 'North Platte', 'NE', '2012-07-11', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50041, '005024', 'Niobrara Grain Haulers', 'FLT', NULL, 'Valentine', 'NE', '2012-10-08', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50046, '005132', 'Crow Butte Logistics', 'FLT', NULL, 'Chadron', 'NE', '2012-12-14', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50056, '005292', 'North Table Carriers Inc', 'FLT', NULL, 'Wheatland', 'WY', '2013-01-14', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50060, '005440', 'Republican Valley Freight', 'FLT', NULL, 'McCook', 'NE', '2013-04-02', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50068, '005567', 'Box Elder Tank Lines', 'FLT', NULL, 'Sterling', 'CO', '2013-07-05', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50075, '005702', 'Smoky Valley Motor Freight', 'FLT', NULL, 'Salina', 'KS', '2013-09-05', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50082, '005820', 'Medicine Bow Heavy Haul', 'FLT', NULL, 'Casper', 'WY', '2013-11-12', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50092, '006004', 'Loess Hills Express Inc', 'FLT', NULL, 'Council Bluffs', 'IA', '2014-01-24', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50094, '006204', 'Tongue River Oilfield Services', 'FLT', NULL, 'Sheridan', 'WY', '2014-04-22', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50102, '006366', 'Frenchman Creek Feeders', 'FLT', NULL, 'Imperial', 'NE', '2014-07-26', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50108, '006656', 'Big Dry Transport', 'FLT', NULL, 'Miles City', 'MT', '2014-10-01', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50118, '006859', 'Cimarron Bend Trucking', 'FLT', NULL, 'Liberal', 'KS', '2014-12-26', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50122, '007131', 'Sawlog Flatbed LLC', 'FLT', NULL, 'Dodge City', 'KS', '2015-03-25', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50129, '007429', 'Arikaree Cattle Transport', 'FLT', NULL, 'Wray', 'CO', '2015-06-02', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50141, '007683', 'Whetstone Milk Haulers', 'FLT', NULL, 'Brookings', 'SD', '2015-07-09', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50148, '007909', 'Bear Butte Carriers', 'FLT', NULL, 'Spearfish', 'SD', '2015-10-26', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50154, '008199', 'Walnut Creek Grain Transport', 'FLT', NULL, 'Great Bend', 'KS', '2016-01-23', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50158, '008479', 'Lonetree Building Supply', 'FLT', NULL, 'Loveland', 'CO', '2016-02-18', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50169, '008694', 'Western Trails Charter Coach', 'FLT', NULL, 'Gering', 'NE', '2016-06-15', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50175, '008918', 'Sugar Valley Beet Haulers', 'FLT', NULL, 'Scottsbluff', 'NE', '2016-08-05', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50179, '009094', 'Elkhorn Poultry Express', 'FLT', NULL, 'Norfolk', 'NE', '2016-09-24', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50189, '009361', 'Big Blue Van & Storage', 'FLT', NULL, 'Beatrice', 'NE', '2016-12-17', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50192, '009561', 'Prairie Dog Courier', 'FLT', NULL, 'Colby', 'KS', '2017-02-25', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50204, '009665', 'Sweetwater Crude Transport', 'FLT', NULL, 'Rawlins', 'WY', '2017-05-12', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50207, '009762', 'Bitter Creek Hauling', 'FLT', NULL, 'Rock Springs', 'WY', '2017-09-11', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50218, '010054', 'Uinta Reefer Lines', 'FLT', NULL, 'Evanston', 'WY', '2017-10-05', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50220, '010292', 'Wasatch Foods Distribution', 'FLT', NULL, 'Salt Lake City', 'UT', '2018-01-04', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50232, '010500', 'Sand Wash Drilling Fluids', 'FLT', NULL, 'Grand Junction', 'CO', '2018-03-08', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50238, '010696', 'Purgatoire Freight Systems', 'FLT', NULL, 'Trinidad', 'CO', '2018-06-08', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50241, '010851', 'Spanish Peaks Moving', 'FLT', NULL, 'Walsenburg', 'CO', '2018-09-09', '2026-03-31');
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50248, '011058', 'Saline River Steel Haulers', 'FLT', NULL, 'Hays', 'KS', '2018-11-17', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50257, '011324', 'Nodaway Valley Express', 'FLT', NULL, 'St. Joseph', 'MO', '2019-01-16', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50263, '011628', 'Grand Prairie Auto Transport', 'FLT', NULL, 'Joplin', 'MO', '2019-04-13', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50272, '011863', 'Antelope Hills Energy Services', 'FLT', NULL, 'Clinton', 'OK', '2019-06-10', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50276, '012086', 'Beaver Flat Produce', 'FLT', NULL, 'Guymon', 'OK', '2019-08-28', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50287, '012378', 'Yellowstone Breaks Lumber', 'FLT', NULL, 'Billings', 'MT', '2019-11-21', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50291, '012483', 'Big Sioux Package Co', 'FLT', NULL, 'Sioux Falls', 'SD', '2020-01-17', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50298, '012735', 'Floyd River Pork Haulers', 'FLT', NULL, 'Sioux City', 'IA', '2020-05-06', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50308, '012923', 'Raccoon River Dedicated', 'FLT', NULL, 'Altoona', 'IA', '2020-07-15', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50312, '013108', 'Skunk River Bulk', 'FLT', NULL, 'Newton', 'IA', '2020-09-04', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50322, '013245', 'High Line Courier', 'FLT', NULL, 'Commerce City', 'CO', '2020-11-03', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50330, '013372', 'Cache Fork Beverage', 'FLT', NULL, 'Loveland', 'CO', '2021-03-06', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50332, '013480', 'Mitchell Pass Ready Mix', 'FLT', NULL, 'Gering', 'NE', '2021-04-09', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50343, '013640', 'Lawrence Fork Custom Harvest', 'FLT', NULL, 'Sidney', 'NE', '2021-06-17', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50349, '013863', 'Rush Creek Wind Services', 'FLT', NULL, 'Limon', 'CO', '2021-10-25', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50355, '013881', 'Platte Bend Refrigerated - Fort Morgan', 'FLT', 50021, 'Fort Morgan', 'CO', '2021-11-19', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50364, '013937', 'Platte Bend Refrigerated - Council Bluffs', 'FLT', 50021, 'Council Bluffs', 'IA', '2022-03-24', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50371, '013977', 'Platte Bend Refrigerated - Dodge City', 'FLT', 50021, 'Dodge City', 'KS', '2022-06-07', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50374, '014013', 'Smoky Valley Motor Freight - Wichita', 'FLT', 50075, 'Wichita', 'KS', '2022-08-19', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50382, '014036', 'Smoky Valley Motor Freight - Western Slope', 'FLT', 50075, 'Grand Junction', 'CO', '2022-11-03', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50388, '014051', 'Dismal River Transport - Omaha', 'FLT', 50031, 'Omaha', 'NE', '2023-01-01', '2026-06-30');
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50399, '014127', 'Dismal River Transport - Cheyenne', 'FLT', 50031, 'Cheyenne', 'WY', '2023-03-14', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50405, '014200', 'Loess Hills Express - Dedicated', 'FLT', 50092, 'Altoona', 'IA', '2023-06-05', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50413, '014218', 'Big Sioux Package - Rapid City', 'FLT', 50291, 'Rapid City', 'SD', '2023-08-27', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50417, '014286', 'Box Elder Tank Lines - Crude', 'FLT', 50068, 'Casper', 'WY', '2023-11-10', NULL);

ALTER TABLE ONLY core.site     ADD CONSTRAINT site_pk PRIMARY KEY (site_id);
ALTER TABLE ONLY core.site     ADD CONSTRAINT site_no_uq UNIQUE (site_no);
ALTER TABLE ONLY core.product  ADD CONSTRAINT product_pk PRIMARY KEY (product_id);
ALTER TABLE ONLY core.product  ADD CONSTRAINT product_code_uq UNIQUE (product_code);
ALTER TABLE ONLY core.employee ADD CONSTRAINT employee_pk PRIMARY KEY (employee_id);
ALTER TABLE ONLY core.employee ADD CONSTRAINT employee_no_uq UNIQUE (employee_no);
ALTER TABLE ONLY core.customer ADD CONSTRAINT customer_pk PRIMARY KEY (customer_id);
ALTER TABLE ONLY core.customer ADD CONSTRAINT customer_no_uq UNIQUE (customer_no);
CREATE INDEX customer_parent_ix ON core.customer (parent_customer_id);
ALTER TABLE ONLY core.customer ADD CONSTRAINT customer_parent_fk FOREIGN KEY (parent_customer_id) REFERENCES core.customer (customer_id);

--
-- PostgreSQL database dump complete
--

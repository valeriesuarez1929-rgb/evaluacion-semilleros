 create database semilleros;
 
 use semilleros;

 create table lotes(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre_cultivo VARCHAR(100),
    area_m2 FLOAT,
    descripcion TEXT,
    cantidad_semillas INT
 );
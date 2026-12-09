USE `API plataforma cursos online`;

create user 'iei_n2_api'@'localhost' identified by 'iein2c2api';

GRANT ALL PRIVILEGES ON API plataforma cursos online.* TO 'iei_n2_api'@'localhost';

flush privileges;

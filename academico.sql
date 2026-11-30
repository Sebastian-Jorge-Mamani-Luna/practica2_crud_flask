-- phpMyAdmin SQL Dump
-- version 5.0.4
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 30-11-2026 a las 22:56:19
-- Versión del servidor: 10.4.16-MariaDB
-- Versión de PHP: 7.4.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academico`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Volcado de datos para la tabla `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Medicina Humana y Cirujía', 'Estudio integral de la salud, diagnóstico médico y cuidado del paciente.'),
(2, 'Arquitectura y Urbanismo', 'Diseño espacial, planificación urbana y proyectos de edificación'),
(3, 'Derecho y Ciencias Políticas', 'Estudio de normas jurídicas, legislación y asesoría legal'),
(4, 'Administración de Empresas', 'Gestión organizacional, finanzas, marketing y negocios');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(1, 'Alejandro', 'Silva', 'alejandro.silva@example.com', 2),
(2, 'Valeria', 'Morales', 'valeria.morales@example.com', 1),
(3, 'Fernando', 'Castro', 'fernando.castro@example.com', 1),
(4, 'Natalia', 'Ríos', 'natalia.rios@example.com', 1),
(5, 'Andrés', 'Gutiérrez', 'andres.gutierrez@example.com', 2),
(6, 'Daniela', 'Medina', 'daniela.medina@example.com', 2),
(7, 'Sebastián', 'Paredes', 'sebastian.paredes@example.com', 2),
(8, 'Gabriela', 'Romero', 'gabriela.romero@example.com', 2),
(9, 'Rodrigo', 'Navarro', 'rodrigo.navarro@example.com', 3),
(10, 'Andrea', 'Espinoza', 'andrea.espinoza@example.com', 3),
(11, 'Javier', 'Delgado', 'javier.delgado@example.com', 3),
(12, 'Paola', 'Benítez', 'paola.benitez@example.com', 4),
(13, 'Gonzalo', 'Ibáñez', 'gonzalo.ibanez@example.com', 4),
(14, 'Claudia', 'Roldán', 'claudia.roldan@example.com', 4),
(15, 'Esteban', 'Mendieta', 'esteban.mendieta@example.com', 4);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `carrera_id` (`carrera_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `estudiantes_ibfk_1` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

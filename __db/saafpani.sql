-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 30, 2025 at 09:13 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `saaf_pani`
--

-- --------------------------------------------------------

--
-- Table structure for table `cancelled_projects`
--

CREATE TABLE `cancelled_projects` (
  `id` int(11) NOT NULL,
  `project_id` int(11) DEFAULT NULL,
  `project_name` varchar(255) DEFAULT NULL,
  `deleted_by` varchar(255) DEFAULT NULL,
  `deleted_at` datetime DEFAULT NULL,
  `delete_type` varchar(50) DEFAULT NULL,
  `zone` enum('North','Center','South') NOT NULL DEFAULT 'North',
  `latitude` varchar(50) DEFAULT NULL,
  `longitude` varchar(50) DEFAULT NULL,
  `division` varchar(100) DEFAULT NULL,
  `district` varchar(100) DEFAULT NULL,
  `tehsil` varchar(100) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  `name` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cancelled_projects`
--

INSERT INTO `cancelled_projects` (`id`, `project_id`, `project_name`, `deleted_by`, `deleted_at`, `delete_type`, `zone`, `latitude`, `longitude`, `division`, `district`, `tehsil`, `status`, `name`) VALUES
(10102, 26774, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10103, 26773, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10104, 26772, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10105, 26771, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10106, 26770, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10107, 26769, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10108, 26768, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10109, 26767, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10110, 26766, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10111, 26765, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10112, 26764, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10113, 26763, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10114, 26762, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10115, 26761, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10116, 26760, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10117, 26759, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10118, 26758, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10119, 26757, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10120, 26756, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10121, 26755, NULL, 'admin', '2025-12-22 14:59:54', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10122, 26754, NULL, 'admin', '2025-12-22 14:59:59', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10123, 26753, NULL, 'admin', '2025-12-22 14:59:59', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10124, 26752, NULL, 'admin', '2025-12-22 14:59:59', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10125, 26751, NULL, 'admin', '2025-12-22 14:59:59', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10126, 26750, NULL, 'admin', '2025-12-22 14:59:59', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10127, 26749, NULL, 'admin', '2025-12-22 14:59:59', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10128, 26800, NULL, 'admin', '2025-12-22 16:03:00', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `drop_projects`
--

CREATE TABLE `drop_projects` (
  `id` int(11) NOT NULL,
  `project_id` int(11) DEFAULT NULL,
  `name` varchar(255) DEFAULT NULL,
  `zone` varchar(100) DEFAULT NULL,
  `division` varchar(100) DEFAULT NULL,
  `district` varchar(100) DEFAULT NULL,
  `tehsil` varchar(100) DEFAULT NULL,
  `status` varchar(100) DEFAULT 'Drop Site',
  `deleted_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `population_count` int(11) DEFAULT NULL,
  `cost` decimal(15,2) DEFAULT NULL,
  `contractor` varchar(255) DEFAULT NULL,
  `plant_type` varchar(100) DEFAULT NULL,
  `latitude` decimal(10,7) DEFAULT NULL,
  `longitude` decimal(10,7) DEFAULT NULL,
  `code` varchar(100) DEFAULT NULL,
  `category` varchar(100) DEFAULT NULL,
  `attachment` varchar(255) DEFAULT NULL,
  `title` varchar(255) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `na` varchar(100) DEFAULT NULL,
  `pp` varchar(100) DEFAULT NULL,
  `uc` varchar(100) DEFAULT NULL,
  `elec_ref_no` varchar(100) DEFAULT NULL,
  `civil_work` varchar(100) DEFAULT NULL,
  `fp_installed` varchar(100) DEFAULT NULL,
  `electricity` varchar(100) DEFAULT NULL,
  `commissioned` varchar(100) DEFAULT NULL,
  `non_commissioned` varchar(100) DEFAULT NULL,
  `image_path` varchar(255) DEFAULT NULL,
  `updated_at` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `validated_at` datetime DEFAULT NULL,
  `due_date` date DEFAULT NULL,
  `contractor_contact` varchar(100) DEFAULT NULL,
  `source` varchar(100) DEFAULT NULL,
  `work_order_date` date DEFAULT NULL,
  `land_ownership` varchar(50) DEFAULT NULL,
  `solar_availability` varchar(255) DEFAULT NULL,
  `attachments` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `notifications`
--

CREATE TABLE `notifications` (
  `id` int(11) NOT NULL,
  `user_to_notify` int(11) DEFAULT NULL,
  `user_id` int(11) DEFAULT NULL,
  `message` text NOT NULL,
  `related_pending_id` int(11) DEFAULT NULL,
  `is_read` tinyint(4) DEFAULT 0,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `onhold_projects`
--

CREATE TABLE `onhold_projects` (
  `id` int(11) NOT NULL,
  `project_id` int(11) DEFAULT NULL,
  `name` varchar(255) DEFAULT NULL,
  `zone` varchar(100) DEFAULT NULL,
  `division` varchar(100) DEFAULT NULL,
  `district` varchar(100) DEFAULT NULL,
  `tehsil` varchar(100) DEFAULT NULL,
  `status` varchar(100) DEFAULT 'On Hold Site',
  `deleted_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `population_count` int(11) DEFAULT NULL,
  `cost` decimal(15,2) DEFAULT NULL,
  `contractor` varchar(255) DEFAULT NULL,
  `plant_type` varchar(100) DEFAULT NULL,
  `latitude` decimal(10,7) DEFAULT NULL,
  `longitude` decimal(10,7) DEFAULT NULL,
  `code` varchar(100) DEFAULT NULL,
  `category` varchar(100) DEFAULT NULL,
  `attachment` varchar(255) DEFAULT NULL,
  `title` varchar(255) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `na` varchar(100) DEFAULT NULL,
  `pp` varchar(100) DEFAULT NULL,
  `uc` varchar(100) DEFAULT NULL,
  `elec_ref_no` varchar(100) DEFAULT NULL,
  `civil_work` varchar(100) DEFAULT NULL,
  `fp_installed` varchar(100) DEFAULT NULL,
  `electricity` varchar(100) DEFAULT NULL,
  `commissioned` varchar(100) DEFAULT NULL,
  `non_commissioned` varchar(100) DEFAULT NULL,
  `image_path` varchar(255) DEFAULT NULL,
  `updated_at` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `validated_at` datetime DEFAULT NULL,
  `due_date` date DEFAULT NULL,
  `contractor_contact` varchar(100) DEFAULT NULL,
  `source` varchar(100) DEFAULT NULL,
  `work_order_date` date DEFAULT NULL,
  `land_ownership` varchar(50) DEFAULT NULL,
  `solar_availability` varchar(255) DEFAULT NULL,
  `attachments` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `project_edits_pending`
--

CREATE TABLE `project_edits_pending` (
  `id` int(11) NOT NULL,
  `project_id` int(11) NOT NULL,
  `editor_user_id` int(11) NOT NULL,
  `change_data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`change_data`)),
  `status` enum('pending','approved','rejected') DEFAULT 'pending',
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `project_summary_table`
--

CREATE TABLE `project_summary_table` (
  `id` int(11) NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `zone` varchar(100) NOT NULL,
  `division` varchar(100) DEFAULT NULL,
  `district` varchar(100) DEFAULT NULL,
  `tehsil` varchar(100) DEFAULT NULL,
  `latitude` varchar(50) DEFAULT NULL,
  `longitude` varchar(50) DEFAULT NULL,
  `code` varchar(50) DEFAULT NULL,
  `category` varchar(100) DEFAULT NULL,
  `plant_type` varchar(100) DEFAULT NULL,
  `population_count` int(11) DEFAULT NULL,
  `cost` decimal(12,2) DEFAULT NULL,
  `status` varchar(50) DEFAULT 'Active',
  `title` varchar(255) DEFAULT NULL,
  `cluster` varchar(100) DEFAULT NULL,
  `sub_project` varchar(50) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `work_order_date` date DEFAULT NULL,
  `contractor` varchar(255) DEFAULT NULL,
  `operator_name` varchar(255) DEFAULT NULL,
  `operator_contact` varchar(50) DEFAULT NULL,
  `elec_ref_no` varchar(100) DEFAULT NULL,
  `remarks` text DEFAULT NULL,
  `deleted_at` datetime DEFAULT NULL,
  `is_deleted` tinyint(1) DEFAULT 0,
  `fp_installed` tinyint(1) DEFAULT 0,
  `commissioned` tinyint(1) DEFAULT 0,
  `non_commissioned` tinyint(1) DEFAULT 0,
  `updated_at` datetime DEFAULT NULL,
  `validated_at` datetime DEFAULT NULL,
  `due_date` datetime DEFAULT NULL,
  `contractor_contact` varchar(20) DEFAULT NULL,
  `source` varchar(50) DEFAULT NULL,
  `land_ownership` varchar(50) DEFAULT NULL,
  `user_locked` tinyint(1) DEFAULT 0,
  `attachments` text DEFAULT NULL,
  `dis_code` varchar(50) DEFAULT NULL,
  `tehsil_code` varchar(50) DEFAULT NULL,
  `created_by` int(11) NOT NULL DEFAULT 0,
  `civil_work_1` decimal(5,2) DEFAULT 0.00,
  `civil_work_2` decimal(5,2) DEFAULT 0.00,
  `civil_work_3` decimal(5,2) DEFAULT 0.00,
  `civil_work_4` decimal(5,2) DEFAULT 0.00,
  `civil_work_5` decimal(5,2) DEFAULT 0.00,
  `civil_work_6` decimal(5,2) DEFAULT 0.00,
  `civil_work_7` decimal(5,2) DEFAULT 0.00,
  `civil_work_8` decimal(5,2) DEFAULT 0.00,
  `electricity_1` decimal(5,2) DEFAULT 0.00,
  `electricity_2` decimal(5,2) DEFAULT 0.00,
  `electricity_3` decimal(5,2) DEFAULT 0.00,
  `civil_work` varchar(255) DEFAULT NULL,
  `electricity` varchar(255) DEFAULT NULL,
  `pp` varchar(255) DEFAULT NULL,
  `uc` varchar(255) DEFAULT NULL,
  `na` varchar(100) DEFAULT NULL,
  `cluster_civil_1` float(5,2) DEFAULT 0.00,
  `cluster_civil_2` float(5,2) DEFAULT 0.00,
  `cluster_civil_3` float(5,2) DEFAULT 0.00,
  `cluster_civil_4` float(5,2) DEFAULT 0.00,
  `cluster_civil_5` float(5,2) DEFAULT 0.00,
  `cluster_civil_6` float(5,2) DEFAULT 0.00,
  `cluster_civil_7` float(5,2) DEFAULT 0.00,
  `cluster_civil_8` float(5,2) DEFAULT 0.00,
  `cluster_civil_9` float(5,2) DEFAULT 0.00,
  `cluster_ohr_1` float(5,2) DEFAULT 0.00,
  `cluster_ohr_2` float(5,2) DEFAULT 0.00,
  `cluster_ohr_3` float(5,2) DEFAULT 0.00,
  `cluster_ohr_4` float(5,2) DEFAULT 0.00,
  `cluster_ohr_5` float(5,2) DEFAULT 0.00,
  `cluster_pipeline_1` float(5,2) DEFAULT 0.00,
  `cluster_pipeline_2` float(5,2) DEFAULT 0.00,
  `cluster_pipeline_3` float(5,2) DEFAULT 0.00,
  `cluster_markaz_1` float(5,2) DEFAULT 0.00,
  `cluster_markaz_2` float(5,2) DEFAULT 0.00,
  `cluster_markaz_3` float(5,2) DEFAULT 0.00,
  `cluster_markaz_4` float(5,2) DEFAULT 0.00,
  `cluster_markaz_5` float(5,2) DEFAULT 0.00,
  `cluster_markaz_6` float(5,2) DEFAULT 0.00,
  `cluster_markaz_7` float(5,2) DEFAULT 0.00,
  `cluster_markaz_8` float(5,2) DEFAULT 0.00,
  `cluster_electricity_1` float(5,2) DEFAULT 0.00,
  `cluster_electricity_2` float(5,2) DEFAULT 0.00,
  `cluster_electricity_3` float(5,2) DEFAULT 0.00,
  `cluster_commissioning` float(5,2) DEFAULT 0.00,
  `solar_availability` enum('Yes','No') DEFAULT 'No',
  `solar` float DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('admin','user','director') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `user_permissions`
--

CREATE TABLE `user_permissions` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_name` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cancelled_projects`
--
ALTER TABLE `cancelled_projects`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `drop_projects`
--
ALTER TABLE `drop_projects`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `notifications`
--
ALTER TABLE `notifications`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `onhold_projects`
--
ALTER TABLE `onhold_projects`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `project_edits_pending`
--
ALTER TABLE `project_edits_pending`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `project_summary_table`
--
ALTER TABLE `project_summary_table`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `user_permissions`
--
ALTER TABLE `user_permissions`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `cancelled_projects`
--
ALTER TABLE `cancelled_projects`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10129;

--
-- AUTO_INCREMENT for table `drop_projects`
--
ALTER TABLE `drop_projects`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT for table `notifications`
--
ALTER TABLE `notifications`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=272;

--
-- AUTO_INCREMENT for table `onhold_projects`
--
ALTER TABLE `onhold_projects`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `project_edits_pending`
--
ALTER TABLE `project_edits_pending`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=158;

--
-- AUTO_INCREMENT for table `project_summary_table`
--
ALTER TABLE `project_summary_table`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27053;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=52;

--
-- AUTO_INCREMENT for table `user_permissions`
--
ALTER TABLE `user_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

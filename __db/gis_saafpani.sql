-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 07, 2026 at 07:24 AM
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
-- Database: `gis_saafpani`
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
(10128, 26800, NULL, 'admin', '2025-12-22 16:03:00', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10129, 41342, 'test user', 'admin', '2025-12-31 10:47:20', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10130, 41341, 'Chapri', 'admin', '2025-12-31 10:47:20', 'Permanent Delete', 'Center', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10131, 41340, 'Awais Riaz', 'admin', '2025-12-31 10:47:20', 'Permanent Delete', 'North', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10132, 41339, NULL, 'admin', '2025-12-31 10:47:20', 'Permanent Delete', 'Center', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10133, 41338, NULL, 'admin', '2025-12-31 10:47:20', 'Permanent Delete', 'Center', '31.533971', '74.345683', NULL, NULL, NULL, NULL, NULL),
(10134, 41337, 'Haji Shah Hussain Dagar', 'admin', '2025-12-31 10:47:20', 'Permanent Delete', 'Center', '31.525036', '74.355803', NULL, NULL, NULL, NULL, NULL),
(10135, 41346, NULL, 'admin', '2025-12-31 11:14:59', 'Permanent Delete', 'North', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10136, 41345, NULL, 'admin', '2025-12-31 11:14:59', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10137, 41344, NULL, 'admin', '2025-12-31 11:14:59', 'Permanent Delete', 'Center', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10138, 41343, NULL, 'admin', '2025-12-31 11:14:59', 'Permanent Delete', 'Center', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10139, 46208, NULL, 'admin', '2026-01-01 15:12:48', 'Permanent Delete', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
(10140, 46207, 'Chapri', 'admin', '2026-01-01 15:12:48', 'Permanent Delete', 'Center', '31.529370', '74.347315', NULL, NULL, NULL, NULL, NULL),
(10141, 46206, 'Haji Shah Hussain Dagar', 'admin', '2026-01-01 15:12:48', 'Permanent Delete', 'South', '31.529370', '74.347315', NULL, NULL, NULL, NULL, NULL),
(10142, 46205, 'Faizan Ali', 'admin', '2026-01-01 15:12:48', 'Permanent Delete', 'North', '31.529370', '74.347315', NULL, NULL, NULL, NULL, NULL),
(10143, 46209, NULL, 'admin', '2026-01-01 15:17:39', 'Permanent Delete', 'North', NULL, NULL, NULL, NULL, NULL, NULL, NULL);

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

--
-- Dumping data for table `notifications`
--

INSERT INTO `notifications` (`id`, `user_to_notify`, `user_id`, `message`, `related_pending_id`, `is_read`, `created_at`) VALUES
(272, 0, NULL, '✅ Your edit for Project ID 46193 has been approved.', NULL, 0, '2026-01-01 13:03:07'),
(273, 0, NULL, '✅ Your edit for Project ID 46193 has been approved.', NULL, 0, '2026-01-01 13:03:10'),
(274, 0, NULL, '✅ Your edit for Project ID 46193 has been approved.', NULL, 0, '2026-01-01 13:04:08'),
(275, 0, NULL, '✅ Your edit for Project ID 46193 has been approved.', NULL, 0, '2026-01-01 13:08:38'),
(276, 0, NULL, '✅ Your edit for Project ID 46192 has been approved.', NULL, 0, '2026-01-01 13:08:41'),
(277, 0, NULL, '✅ Your edit for Project ID 46192 has been approved.', NULL, 0, '2026-01-01 13:08:43'),
(278, 0, NULL, '❌ Your edit for Project ID 46194 has been rejected.', NULL, 0, '2026-01-01 13:38:28'),
(279, 0, NULL, '✅ Your edit for Project ID 46194 has been approved.', NULL, 0, '2026-01-01 13:39:31'),
(280, 0, NULL, '✅ Your edit for Project ID 46194 has been approved.', NULL, 0, '2026-01-01 13:41:19'),
(281, 0, NULL, '✅ Your edit for Project ID 46191 has been approved.', NULL, 0, '2026-01-01 13:42:58'),
(282, 0, NULL, '✅ Your edit for Project ID 46191 has been approved.', NULL, 0, '2026-01-01 13:43:54'),
(283, 0, NULL, '✅ Your edit for Project ID 46193 has been approved.', NULL, 0, '2026-01-01 13:45:22'),
(284, 0, NULL, '✅ Your edit for Project ID 46193 has been approved.', NULL, 0, '2026-01-01 13:46:12'),
(285, 0, NULL, '✅ Your edit for Project ID 46190 has been approved.', NULL, 0, '2026-01-01 13:49:21'),
(286, 0, NULL, '✅ Your edit for Project ID 46190 has been approved.', NULL, 0, '2026-01-01 13:50:00'),
(287, 0, NULL, '✅ Your edit for Project ID 46189 has been approved.', NULL, 0, '2026-01-01 13:51:48'),
(288, 0, NULL, '✅ Your edit for Project ID 46189 has been approved.', NULL, 0, '2026-01-01 13:53:17'),
(289, 0, NULL, '✅ Your edit for Project ID 46188 has been approved.', NULL, 0, '2026-01-01 13:58:54'),
(290, 0, NULL, '✅ Your edit for Project ID 46188 has been approved.', NULL, 0, '2026-01-01 13:59:41'),
(291, 0, NULL, '✅ Your edit for Project ID 46204 has been approved.', NULL, 0, '2026-01-01 14:12:34'),
(292, 0, NULL, '✅ Your edit for Project ID 46204 has been approved.', NULL, 0, '2026-01-01 14:13:05'),
(293, 0, NULL, '✅ Your edit for Project ID 46203 has been approved.', NULL, 0, '2026-01-01 14:14:02'),
(294, 0, NULL, '✅ Your edit for Project ID 46203 has been approved.', NULL, 0, '2026-01-01 14:14:32'),
(295, 0, NULL, '✅ Your edit for Project ID 46204 has been approved.', NULL, 0, '2026-01-01 14:14:59'),
(296, 0, NULL, '✅ Your edit for Project ID 46202 has been approved.', NULL, 0, '2026-01-01 14:23:29'),
(297, 0, NULL, '✅ Your edit for Project ID 46201 has been approved.', NULL, 0, '2026-01-01 14:28:20'),
(298, 0, NULL, '✅ Your edit for Project ID 46201 has been approved.', NULL, 0, '2026-01-01 14:29:01'),
(299, 0, NULL, '✅ Your edit for Project ID 46201 has been approved.', NULL, 0, '2026-01-01 14:33:42'),
(300, 0, NULL, '✅ Your edit for Project ID 46195 has been approved.', NULL, 0, '2026-01-01 16:39:12'),
(301, 0, NULL, '✅ Your edit for Project ID 46195 has been approved.', NULL, 0, '2026-01-01 16:40:56'),
(302, 0, NULL, '✅ Your edit for Project ID 46239 has been approved.', NULL, 0, '2026-01-02 11:38:09'),
(303, 0, NULL, '✅ Your edit for Project ID 46279 has been approved.', NULL, 0, '2026-01-02 11:50:05'),
(304, 0, NULL, '✅ Your edit for Project ID 46278 has been approved.', NULL, 0, '2026-01-02 11:53:07'),
(305, 0, NULL, '✅ Your edit for Project ID 50756 has been approved.', NULL, 0, '2026-01-03 15:22:58'),
(306, 0, NULL, '✅ Your edit for Project ID 60467 has been approved.', NULL, 0, '2026-01-03 16:48:10'),
(307, 0, NULL, '✅ Your edit for Project ID 60485 has been approved.', NULL, 0, '2026-01-04 11:15:18'),
(308, 0, NULL, '✅ Your edit for Project ID 60485 has been approved.', NULL, 0, '2026-01-04 11:15:40'),
(309, 0, NULL, '✅ Your edit for Project ID 65202 has been approved.', NULL, 0, '2026-01-04 11:21:46'),
(310, 0, NULL, '✅ Your edit for Project ID 65203 has been approved.', NULL, 0, '2026-01-04 11:23:23'),
(311, 0, NULL, '✅ Your edit for Project ID 65210 has been approved.', NULL, 0, '2026-01-04 11:48:27'),
(312, 0, NULL, '✅ Your edit for Project ID 65210 has been approved.', NULL, 0, '2026-01-04 11:50:33'),
(313, 0, NULL, '✅ Your edit for Project ID 65208 has been approved.', NULL, 0, '2026-01-04 11:51:25'),
(314, 0, NULL, '✅ Your edit for Project ID 65209 has been approved.', NULL, 0, '2026-01-04 11:52:21'),
(315, 0, NULL, '✅ Your edit for Project ID 69929 has been approved.', NULL, 0, '2026-01-05 09:57:27'),
(316, 0, NULL, '✅ Your edit for Project ID 69929 has been approved.', NULL, 0, '2026-01-05 10:02:10'),
(317, 0, NULL, '✅ Your edit for Project ID 69935 has been approved.', NULL, 0, '2026-01-05 10:03:29'),
(318, 0, NULL, '✅ Your edit for Project ID 69934 has been approved.', NULL, 0, '2026-01-05 10:16:04'),
(319, 0, NULL, '✅ Your edit for Project ID 69933 has been approved.', NULL, 0, '2026-01-05 10:17:23'),
(320, 0, NULL, '✅ Your edit for Project ID 69934 has been approved.', NULL, 0, '2026-01-05 10:17:57'),
(321, 0, NULL, '✅ Your edit for Project ID 69916 has been approved.', NULL, 0, '2026-01-05 10:19:15'),
(322, 0, NULL, '✅ Your edit for Project ID 69932 has been approved.', NULL, 0, '2026-01-05 10:20:16'),
(323, 0, NULL, '✅ Your edit for Project ID 69931 has been approved.', NULL, 0, '2026-01-05 10:21:16'),
(324, 0, NULL, '✅ Your edit for Project ID 69930 has been approved.', NULL, 0, '2026-01-05 10:22:07'),
(325, 0, NULL, '✅ Your edit for Project ID 69928 has been approved.', NULL, 0, '2026-01-05 10:23:31'),
(326, 0, NULL, '✅ Your edit for Project ID 69934 has been approved.', NULL, 0, '2026-01-05 10:25:14'),
(327, 0, NULL, '✅ Your edit for Project ID 69935 has been approved.', NULL, 0, '2026-01-05 10:26:00'),
(328, 0, NULL, '✅ Your edit for Project ID 69934 has been approved.', NULL, 0, '2026-01-05 10:26:52'),
(329, 0, NULL, '✅ Your edit for Project ID 69927 has been approved.', NULL, 0, '2026-01-05 10:28:09'),
(330, 0, NULL, '✅ Your edit for Project ID 69941 has been approved.', NULL, 0, '2026-01-05 16:46:05'),
(331, 0, NULL, '✅ Your edit for Project ID 69940 has been approved.', NULL, 0, '2026-01-05 16:56:31'),
(332, 0, NULL, '✅ Your edit for Project ID 69947 has been approved.', NULL, 0, '2026-01-06 12:19:15'),
(333, 0, NULL, '✅ Your edit for Project ID 69953 has been approved.', NULL, 0, '2026-01-06 12:31:51'),
(334, 0, NULL, '✅ Your edit for Project ID 69957 has been approved.', NULL, 0, '2026-01-06 13:02:58'),
(335, 0, NULL, '✅ Your edit for Project ID 69963 has been approved.', NULL, 0, '2026-01-06 13:22:38'),
(336, 0, NULL, '✅ Your edit for Project ID 69966 has been approved.', NULL, 0, '2026-01-06 14:58:47'),
(337, 0, NULL, '✅ Your edit for Project ID 69966 has been approved.', NULL, 0, '2026-01-06 14:59:11'),
(338, 0, NULL, '✅ Your edit for Project ID 69975 has been approved.', NULL, 0, '2026-01-06 15:43:00'),
(339, 0, NULL, '✅ Your edit for Project ID 69982 has been approved.', NULL, 0, '2026-01-06 16:02:53'),
(340, 0, NULL, '✅ Your edit for Project ID 69982 has been approved.', NULL, 0, '2026-01-06 16:03:27'),
(341, 0, NULL, '✅ Your edit for Project ID 69981 has been approved.', NULL, 0, '2026-01-06 16:41:06');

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

--
-- Dumping data for table `project_edits_pending`
--

INSERT INTO `project_edits_pending` (`id`, `project_id`, `editor_user_id`, `change_data`, `status`, `created_at`) VALUES
(188, 46239, 0, '{\"name\": \"Manna Siri Ram\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"None\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"RO\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Bahawalnagar\", \"tehsil\": \"Minchanabad\", \"division\": \"Bahawalpur\", \"zone\": \"South\", \"latitude\": \"30.249306\", \"longitude\": \"73.889825\", \"remarks\": \"None\", \"contractor\": \"None\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-02 11:37:55\", \"validated_at\": \"2026-01-02 11:37:55\", \"attachments\": \"[]\"}', 'approved', '2026-01-02 11:37:55'),
(189, 46279, 0, '{\"name\": \"Manna Siri Ram\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"None\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"RO\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Bahawalnagar\", \"tehsil\": \"Minchanabad\", \"division\": \"Bahawalpur\", \"zone\": \"South\", \"latitude\": \"30.249306\", \"longitude\": \"73.889825\", \"remarks\": \"None\", \"contractor\": \"Hussan\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Police Station\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-02 11:49:59\", \"validated_at\": \"2026-01-02 11:49:59\", \"attachments\": \"[]\"}', 'approved', '2026-01-02 11:49:59'),
(190, 46278, 0, '{\"name\": \"Mathela Qaim Ka\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"None\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"RO\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Bahawalnagar\", \"tehsil\": \"Minchanabad\", \"division\": \"Bahawalpur\", \"zone\": \"South\", \"latitude\": \"30.332811\", \"longitude\": \"73.891609\", \"remarks\": \"None\", \"contractor\": \"Raza\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Police Station\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-02 11:53:02\", \"validated_at\": \"2026-01-02 11:53:02\", \"attachments\": \"[]\"}', 'approved', '2026-01-02 11:53:02'),
(191, 50756, 0, '{\"name\": \"DULTALA PUR\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"None\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": null, \"work_order_date\": null, \"district\": \"Rawalpindi\", \"tehsil\": \"Kallar Sayedan\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.454524\", \"longitude\": \"73.309985\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": null, \"population_count\": 0, \"status\": \"Not Started\", \"updated_at\": \"2026-01-03 15:22:51\", \"validated_at\": \"2026-01-03 15:22:51\", \"attachments\": \"[]\"}', 'approved', '2026-01-03 15:22:51'),
(192, 60467, 0, '{\"name\": \"DHOKE GORIA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.897106\", \"longitude\": \"72.381719\", \"remarks\": \"Not Started\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": null, \"civil_work_1\": 0.0, \"civil_work_2\": 9.75, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 0.0, \"electricity_2\": 2.5, \"electricity_3\": 0.0, \"fp_installed\": 0.0, \"solar\": 0.0, \"commissioned\": 0.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-03 16:48:04\", \"validated_at\": \"2026-01-03 16:48:04\", \"attachments\": \"[]\"}', 'approved', '2026-01-03 16:48:04'),
(193, 60485, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Mosque\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 0.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-04 11:15:13\", \"validated_at\": \"2026-01-04 11:15:13\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:15:13'),
(194, 60485, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Mosque\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-04 11:15:35\", \"validated_at\": \"2026-01-04 11:15:35\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:15:35'),
(195, 65202, 0, '{\"name\": \"TALAGANG\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.91456\", \"longitude\": \"72.41731\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-04 11:21:36\", \"validated_at\": \"2026-01-04 11:21:36\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:21:36'),
(196, 65203, 0, '{\"name\": \"MORAT\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.907747\", \"longitude\": \"72.471205\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-04 11:23:15\", \"validated_at\": \"2026-01-04 11:23:15\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:23:15'),
(197, 65210, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 0.0, \"commissioned\": 0.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-04 11:48:22\", \"validated_at\": \"2026-01-04 11:48:22\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:48:22'),
(198, 65210, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-04 11:50:27\", \"validated_at\": \"2026-01-04 11:50:27\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:50:27'),
(199, 65208, 0, '{\"name\": \"GORLA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.831455\", \"longitude\": \"72.503664\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-04 11:51:19\", \"validated_at\": \"2026-01-04 11:51:19\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:51:19'),
(200, 65209, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Police Station\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-04 11:52:13\", \"validated_at\": \"2026-01-04 11:52:13\", \"attachments\": \"[]\"}', 'approved', '2026-01-04 11:52:13'),
(201, 69929, 0, '{\"name\": \"DHOKE GORIA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.897106\", \"longitude\": \"72.381719\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 09:57:19\", \"validated_at\": \"2026-01-05 09:57:19\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 09:57:19'),
(202, 69929, 0, '{\"name\": \"DHOKE GORIA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.897106\", \"longitude\": \"72.381719\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-05 10:02:02\", \"validated_at\": \"2026-01-05 10:02:02\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:02:02'),
(203, 69935, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Police Station\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:03:22\", \"validated_at\": \"2026-01-05 10:03:22\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:03:22'),
(204, 69934, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"Yes\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:15:56\", \"validated_at\": \"2026-01-05 10:15:56\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:15:56'),
(205, 69933, 0, '{\"name\": \"GORLA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.831455\", \"longitude\": \"72.503664\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"Yes\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:17:14\", \"validated_at\": \"2026-01-05 10:17:14\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:17:14'),
(206, 69934, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"Yes\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:17:49\", \"validated_at\": \"2026-01-05 10:17:49\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:17:49'),
(207, 69916, 0, '{\"name\": \"PALRA WALA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.710312\", \"longitude\": \"72.28108\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Police Station\", \"solar_availability\": \"Yes\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:19:04\", \"validated_at\": \"2026-01-05 10:19:04\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:19:04'),
(208, 69932, 0, '{\"name\": \"THIKRIAN\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.868065\", \"longitude\": \"72.371707\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:20:08\", \"validated_at\": \"2026-01-05 10:20:08\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:20:08'),
(209, 69931, 0, '{\"name\": \"SULMANABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.80527\", \"longitude\": \"72.273705\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:21:08\", \"validated_at\": \"2026-01-05 10:21:08\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:21:08'),
(210, 69930, 0, '{\"name\": \"ROOMIAN\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.858125\", \"longitude\": \"72.295817\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:21:55\", \"validated_at\": \"2026-01-05 10:21:55\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:21:55'),
(211, 69928, 0, '{\"name\": \"MORAT\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.907747\", \"longitude\": \"72.471205\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Police Station\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:23:23\", \"validated_at\": \"2026-01-05 10:23:23\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:23:23'),
(212, 69934, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"Yes\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:25:05\", \"validated_at\": \"2026-01-05 10:25:05\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:25:05'),
(213, 69935, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Police Station\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-05 10:25:51\", \"validated_at\": \"2026-01-05 10:25:51\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:25:51'),
(214, 69934, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"Yes\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 0.0, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:26:44\", \"validated_at\": \"2026-01-05 10:26:44\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:26:44');
INSERT INTO `project_edits_pending` (`id`, `project_id`, `editor_user_id`, `change_data`, `status`, `created_at`) VALUES
(215, 69927, 0, '{\"name\": \"TALAGANG\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Talagang\", \"tehsil\": \"Talagang\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"32.91456\", \"longitude\": \"72.41731\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 10:28:02\", \"validated_at\": \"2026-01-05 10:28:02\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 10:28:02'),
(216, 69941, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 0.0, \"electricity_2\": 0.0, \"electricity_3\": 0.0, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 16:45:59\", \"validated_at\": \"2026-01-05 16:45:59\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 16:45:59'),
(217, 69940, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 0.0, \"electricity_2\": 0.0, \"electricity_3\": 0.0, \"fp_installed\": 0.0, \"solar\": 0.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-05 16:56:25\", \"validated_at\": \"2026-01-05 16:56:25\", \"attachments\": \"[]\"}', 'approved', '2026-01-05 16:56:25'),
(218, 69947, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 0.0, \"electricity_2\": 0.0, \"electricity_3\": 0.0, \"fp_installed\": 0.0, \"solar\": 0.0, \"commissioned\": 0.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Not Started\", \"updated_at\": \"2026-01-06 12:19:09\", \"validated_at\": \"2026-01-06 12:19:09\", \"attachments\": \"[\\\"None_None_001.jpg\\\"]\"}', 'approved', '2026-01-06 12:19:09'),
(219, 69953, 0, '{\"name\": \"JABA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.814079\", \"longitude\": \"72.246284\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-06 12:31:43\", \"validated_at\": \"2026-01-06 12:31:43\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 12:31:43'),
(220, 69957, 0, '{\"name\": \"GORLA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.831455\", \"longitude\": \"72.503664\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"Yes\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-06 13:02:53\", \"validated_at\": \"2026-01-06 13:02:53\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 13:02:53'),
(221, 69963, 0, '{\"name\": \"GORLA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.831455\", \"longitude\": \"72.503664\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Health\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-06 13:22:32\", \"validated_at\": \"2026-01-06 13:22:32\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 13:22:32'),
(222, 69966, 0, '{\"name\": \"ROOMIAN\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.858125\", \"longitude\": \"72.295817\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-06 14:58:41\", \"validated_at\": \"2026-01-06 14:58:41\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 14:58:41'),
(223, 69966, 0, '{\"name\": \"ROOMIAN\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.858125\", \"longitude\": \"72.295817\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 0.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-06 14:59:06\", \"validated_at\": \"2026-01-06 14:59:06\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 14:59:06'),
(224, 69975, 0, '{\"name\": \"GORLA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.831455\", \"longitude\": \"72.503664\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 6.5, \"civil_work_2\": 9.75, \"civil_work_3\": 3.25, \"civil_work_4\": 13.0, \"civil_work_5\": 13.0, \"civil_work_6\": 6.5, \"civil_work_7\": 6.5, \"civil_work_8\": 6.5, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-06 15:42:54\", \"validated_at\": \"2026-01-06 15:42:54\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 15:42:54'),
(225, 69982, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Cluster\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": 0.0, \"population_count\": 0, \"cluster_civil_1\": 1.0, \"cluster_civil_2\": 1.0, \"cluster_civil_3\": 5.0, \"cluster_civil_4\": 3.0, \"cluster_civil_5\": 3.0, \"cluster_civil_6\": 5.0, \"cluster_civil_7\": 5.0, \"cluster_civil_8\": 1.0, \"cluster_civil_9\": 1.0, \"cluster_ohr_1\": 5.0, \"cluster_ohr_2\": 10.0, \"cluster_ohr_3\": 10.0, \"cluster_ohr_4\": 5.0, \"cluster_ohr_5\": 5.0, \"cluster_pipeline_1\": 5.0, \"cluster_pipeline_2\": 10.0, \"cluster_pipeline_3\": 5.0, \"cluster_markaz_1\": 1.0, \"cluster_markaz_2\": 1.0, \"cluster_markaz_3\": 2.0, \"cluster_markaz_4\": 1.0, \"cluster_markaz_5\": 2.0, \"cluster_markaz_6\": 1.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 1.25, \"cluster_electricity_2\": 2.5, \"cluster_electricity_3\": 1.25, \"cluster_commissioning\": 5.0, \"fp_installed\": 0.0, \"commissioned\": 0.0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 0.0, \"electricity_2\": 0.0, \"electricity_3\": 0.0, \"solar\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-06 16:02:48\", \"validated_at\": \"2026-01-06 16:02:48\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 16:02:48'),
(226, 69982, 0, '{\"name\": \"QAZI ABAD\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Cluster\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.813751\", \"longitude\": \"72.507298\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": 0.0, \"population_count\": 0, \"cluster_civil_1\": 1.0, \"cluster_civil_2\": 1.0, \"cluster_civil_3\": 5.0, \"cluster_civil_4\": 3.0, \"cluster_civil_5\": 3.0, \"cluster_civil_6\": 5.0, \"cluster_civil_7\": 5.0, \"cluster_civil_8\": 1.0, \"cluster_civil_9\": 1.0, \"cluster_ohr_1\": 5.0, \"cluster_ohr_2\": 10.0, \"cluster_ohr_3\": 10.0, \"cluster_ohr_4\": 5.0, \"cluster_ohr_5\": 5.0, \"cluster_pipeline_1\": 5.0, \"cluster_pipeline_2\": 10.0, \"cluster_pipeline_3\": 5.0, \"cluster_markaz_1\": 1.0, \"cluster_markaz_2\": 1.0, \"cluster_markaz_3\": 2.0, \"cluster_markaz_4\": 1.0, \"cluster_markaz_5\": 2.0, \"cluster_markaz_6\": 1.0, \"cluster_markaz_7\": 1.0, \"cluster_markaz_8\": 1.0, \"cluster_electricity_1\": 1.25, \"cluster_electricity_2\": 2.5, \"cluster_electricity_3\": 1.25, \"cluster_commissioning\": 5.0, \"fp_installed\": 0.0, \"commissioned\": 0.0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 0.0, \"electricity_2\": 0.0, \"electricity_3\": 0.0, \"solar\": 0.0, \"status\": \"Completed\", \"updated_at\": \"2026-01-06 16:03:22\", \"validated_at\": \"2026-01-06 16:03:22\", \"attachments\": \"[]\"}', 'approved', '2026-01-06 16:03:22'),
(227, 69981, 0, '{\"name\": \"GORLA\", \"code\": \"None\", \"title\": \"None\", \"cluster\": \"5\", \"sub_project\": \"None\", \"description\": \"None\", \"plant_type\": \"None\", \"category\": \"Stand Alone\", \"work_order_date\": null, \"district\": \"Attock\", \"tehsil\": \"Attock\", \"division\": \"Rawalpindi\", \"zone\": \"North\", \"latitude\": \"33.831455\", \"longitude\": \"72.503664\", \"remarks\": \"None\", \"contractor\": \"FWO\", \"contractor_contact\": \"None\", \"source\": null, \"land_ownership\": \"Education\", \"solar_availability\": \"No\", \"population_count\": 0, \"civil_work_1\": 0.0, \"civil_work_2\": 0.0, \"civil_work_3\": 0.0, \"civil_work_4\": 0.0, \"civil_work_5\": 0.0, \"civil_work_6\": 0.0, \"civil_work_7\": 0.0, \"civil_work_8\": 0.0, \"electricity_1\": 1.25, \"electricity_2\": 2.5, \"electricity_3\": 1.25, \"fp_installed\": 20.0, \"solar\": 5.0, \"commissioned\": 5.0, \"cluster_civil_1\": 0.0, \"cluster_civil_2\": 0.0, \"cluster_civil_3\": 0.0, \"cluster_civil_4\": 0.0, \"cluster_civil_5\": 0.0, \"cluster_civil_6\": 0.0, \"cluster_civil_7\": 0.0, \"cluster_civil_8\": 0.0, \"cluster_civil_9\": 0.0, \"cluster_ohr_1\": 0.0, \"cluster_ohr_2\": 0.0, \"cluster_ohr_3\": 0.0, \"cluster_ohr_4\": 0.0, \"cluster_ohr_5\": 0.0, \"cluster_pipeline_1\": 0.0, \"cluster_pipeline_2\": 0.0, \"cluster_pipeline_3\": 0.0, \"cluster_markaz_1\": 0.0, \"cluster_markaz_2\": 0.0, \"cluster_markaz_3\": 0.0, \"cluster_markaz_4\": 0.0, \"cluster_markaz_5\": 0.0, \"cluster_markaz_6\": 0.0, \"cluster_markaz_7\": 0.0, \"cluster_markaz_8\": 0.0, \"cluster_electricity_1\": 0.0, \"cluster_electricity_2\": 0.0, \"cluster_electricity_3\": 0.0, \"cluster_commissioning\": 0.0, \"status\": \"In Progress\", \"updated_at\": \"2026-01-06 16:41:01\", \"validated_at\": \"2026-01-06 16:41:01\", \"attachments\": \"[\\\"None_None_001.png\\\"]\"}', 'approved', '2026-01-06 16:41:01');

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
  `solar` float DEFAULT 0,
  `is_draft` tinyint(1) DEFAULT 0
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

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password`, `role`) VALUES
(52, 'Testing', 'scrypt:32768:8:1$umoK5W3dvwtTrimM$3e1d59c620c985d6e7d7911ed88040f5b9d9f42e66d4579acf5caf58c29c679abf5dbf8679cc4b11e63d2c69af1cfaa4eaf2c3478a0ca376dfaf20ef3fae3f31', 'admin'),
(53, 'ali', 'scrypt:32768:8:1$8qov4a7HVXEhajOy$2a98d69416671023f0c2437ce1187a7b3c700f75ca4a715db538b150d889d3103eab98257699e97002ce718e7a959a8206bb0f2a21aa5ccb055c90aea5f623dc', 'admin'),
(54, 'Hassan', 'scrypt:32768:8:1$l73jCWezqwFcX5AH$3b1a48f426f7924759e3345786268dade90dda3b0917da0deec1143b4f3380f76c3747bcc237617e3ef95fad105c8f0e4b593b0cb9663a3c7d902f893f71e5b9', 'admin'),
(55, 'hamza', 'scrypt:32768:8:1$GsNvDBvNKdLWcMxo$469293d3fcfc2b78a2140042f4eba60676c1b5bac89350cba8e4fb96a27d849f0cd75fa94e50945f9ed8b35da1866184d0139bc065ebd88af9cfed0239a21bc1', 'user');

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
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10144;

--
-- AUTO_INCREMENT for table `drop_projects`
--
ALTER TABLE `drop_projects`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT for table `notifications`
--
ALTER TABLE `notifications`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=342;

--
-- AUTO_INCREMENT for table `onhold_projects`
--
ALTER TABLE `onhold_projects`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `project_edits_pending`
--
ALTER TABLE `project_edits_pending`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=228;

--
-- AUTO_INCREMENT for table `project_summary_table`
--
ALTER TABLE `project_summary_table`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=74703;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=56;

--
-- AUTO_INCREMENT for table `user_permissions`
--
ALTER TABLE `user_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

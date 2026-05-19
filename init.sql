CREATE DATABASE IF NOT EXISTS woojooverse CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE woojooverse;

CREATE TABLE IF NOT EXISTS users (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    username      VARCHAR(50)  NOT NULL UNIQUE,
    email         VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255),
    google_sub    VARCHAR(100) UNIQUE,
    created_at    DATETIME     DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS todo_items (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    user_id          INT         NOT NULL,
    type             VARCHAR(20) NOT NULL COMMENT 'todo|event|journal|trip',
    date_key         VARCHAR(10) NOT NULL COMMENT 'YYYY-MM-DD',
    done             TINYINT(1)  DEFAULT 0,
    sort_order       INT         DEFAULT 0,

    -- todo
    text             VARCHAR(500),

    -- event
    title            VARCHAR(200),
    event_month      VARCHAR(10),
    event_day        VARCHAR(10),

    -- journal
    journal_content  TEXT,

    -- trip
    trip_city        VARCHAR(100),
    trip_country     VARCHAR(100),
    trip_start_key   VARCHAR(10),
    trip_end_key     VARCHAR(10),
    trip_start_text  VARCHAR(50),
    trip_end_text    VARCHAR(50),
    trip_image_url   VARCHAR(500),

    created_at       DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at       DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_date (user_id, date_key)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

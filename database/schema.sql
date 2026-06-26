CREATE DATABASE IF NOT EXISTS inwi_web CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE inwi_web;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS faq_items;
DROP TABLE IF EXISTS support_tickets;
DROP TABLE IF EXISTS notifications;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS bills;
DROP TABLE IF EXISTS recharges;
DROP TABLE IF EXISTS recharge_types;
DROP TABLE IF EXISTS usage_records;
DROP TABLE IF EXISTS subscriptions;
DROP TABLE IF EXISTS users;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    phone VARCHAR(30) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    address VARCHAR(255),
    profile_photo VARCHAR(255),
    balance DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    role VARCHAR(20) NOT NULL DEFAULT 'client',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE subscriptions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    plan_name VARCHAR(100) NOT NULL,
    plan_type VARCHAR(50) NOT NULL,
    monthly_price DECIMAL(10,2) NOT NULL,
    internet_limit_gb DECIMAL(8,2) NOT NULL DEFAULT 0.00,
    calls_limit_min INT NOT NULL DEFAULT 0,
    sms_limit INT NOT NULL DEFAULT 0,
    status VARCHAR(30) NOT NULL DEFAULT 'active',
    start_date DATE NOT NULL,
    end_date DATE,
    CONSTRAINT fk_subscriptions_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE usage_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    internet_used_gb DECIMAL(8,2) NOT NULL DEFAULT 0.00,
    calls_used_min INT NOT NULL DEFAULT 0,
    sms_used INT NOT NULL DEFAULT 0,
    period_start DATE NOT NULL,
    period_end DATE NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_usage_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE recharge_types (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) NOT NULL UNIQUE,
    description TEXT,
    validity_days INT NOT NULL DEFAULT 7,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
) ENGINE=InnoDB;

CREATE TABLE recharges (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    recharge_type_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'confirmed',
    reference VARCHAR(80) NOT NULL UNIQUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_recharges_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT fk_recharges_type FOREIGN KEY (recharge_type_id) REFERENCES recharge_types(id)
) ENGINE=InnoDB;

CREATE TABLE bills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    bill_number VARCHAR(80) NOT NULL UNIQUE,
    amount DECIMAL(10,2) NOT NULL,
    due_date DATE NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'unpaid',
    period_label VARCHAR(80) NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_bills_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    bill_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    method VARCHAR(50) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'paid',
    reference VARCHAR(80) NOT NULL UNIQUE,
    paid_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_payments_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT fk_payments_bill FOREIGN KEY (bill_id) REFERENCES bills(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(80) NOT NULL UNIQUE,
    slug VARCHAR(80) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT NOT NULL,
    name VARCHAR(120) NOT NULL,
    brand VARCHAR(80) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    image_url VARCHAR(255),
    stock INT NOT NULL DEFAULT 0,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    CONSTRAINT fk_products_category FOREIGN KEY (category_id) REFERENCES categories(id)
) ENGINE=InnoDB;

CREATE TABLE notifications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(120) NOT NULL,
    message TEXT NOT NULL,
    notification_type VARCHAR(50) NOT NULL DEFAULT 'info',
    is_read BOOLEAN NOT NULL DEFAULT FALSE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_notifications_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE support_tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    subject VARCHAR(140) NOT NULL,
    message TEXT NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'open',
    priority VARCHAR(30) NOT NULL DEFAULT 'normal',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_tickets_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE faq_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question VARCHAR(255) NOT NULL,
    answer TEXT NOT NULL,
    category VARCHAR(80) NOT NULL DEFAULT 'general',
    is_active BOOLEAN NOT NULL DEFAULT TRUE
) ENGINE=InnoDB;

INSERT INTO users (id, full_name, email, phone, password_hash, address, balance)
VALUES (1, 'Client Demo', 'client@demo.ma', '0612345678', 'pbkdf2:sha256:260000$academique$a6978e647b0698595c22008b7b800d3a0557c8e7652c9b23471fdcf1ae56ff52', 'Casablanca', 120.00);

INSERT INTO subscriptions (user_id, plan_name, plan_type, monthly_price, internet_limit_gb, calls_limit_min, sms_limit, status, start_date)
VALUES (1, 'Forfait Win 99', 'mobile', 99.00, 20.00, 300, 100, 'active', '2026-01-01');

INSERT INTO usage_records (user_id, internet_used_gb, calls_used_min, sms_used, period_start, period_end)
VALUES (1, 8.75, 124, 32, '2026-06-01', '2026-06-30');

INSERT INTO recharge_types (id, name, code, description, validity_days) VALUES
(1, 'Recharge Koulchi', 'KOULCHI', 'Internet, appels et SMS dans une seule recharge.', 7),
(2, 'Recharge Internet', 'INTERNET', 'Data mobile pour navigation et streaming.', 15),
(3, 'Recharge Reseaux Sociaux', 'SOCIAL', 'Pass dedie aux reseaux sociaux.', 7),
(4, 'Recharge International', 'INTERNATIONAL', 'Credit pour appels vers l international.', 30);

INSERT INTO recharges (user_id, recharge_type_id, amount, status, reference)
VALUES (1, 1, 50.00, 'confirmed', 'RCH-DEMO-001'), (1, 2, 30.00, 'confirmed', 'RCH-DEMO-002');

INSERT INTO bills (id, user_id, bill_number, amount, due_date, status, period_label)
VALUES
(1, 1, 'INV-2026-0001', 99.00, '2026-06-30', 'unpaid', 'Juin 2026'),
(2, 1, 'INV-2026-0000', 99.00, '2026-05-31', 'paid', 'Mai 2026');

INSERT INTO payments (user_id, bill_id, amount, method, status, reference)
VALUES (1, 2, 99.00, 'carte', 'paid', 'PAY-DEMO-001');

INSERT INTO categories (id, name, slug) VALUES
(1, 'Smartphones', 'smartphones'),
(2, 'Tablettes', 'tablettes'),
(3, 'Accessoires', 'accessoires');

INSERT INTO products (category_id, name, brand, description, price, image_url, stock) VALUES
(1, 'Galaxy A35', 'Samsung', 'Smartphone 5G avec grand ecran AMOLED.', 3299.00, '/static/images/phone.svg', 8),
(1, 'Redmi Note 13', 'Xiaomi', 'Smartphone performant pour usage quotidien.', 2199.00, '/static/images/phone-alt.svg', 12),
(2, 'Tab M10', 'Lenovo', 'Tablette familiale avec ecran 10 pouces.', 2499.00, '/static/images/tablet.svg', 5),
(3, 'Routeur 4G', 'Inwi', 'Routeur compact pour connexion maison.', 499.00, '/static/images/router.svg', 20),
(3, 'Ecouteurs Bluetooth', 'JBL', 'Ecouteurs sans fil avec boitier de charge.', 699.00, '/static/images/accessory.svg', 15);

INSERT INTO notifications (user_id, title, message, notification_type, is_read) VALUES
(1, 'Alerte consommation', 'Vous avez consomme 8.75 GB sur votre forfait actuel.', 'warning', FALSE),
(1, 'Recharge confirmee', 'Votre recharge demo a ete ajoutee a votre compte.', 'success', FALSE);

INSERT INTO support_tickets (user_id, subject, message, status, priority)
VALUES (1, 'Question sur ma facture', 'Je souhaite comprendre le detail de ma derniere facture.', 'open', 'normal');

INSERT INTO faq_items (question, answer, category) VALUES
('Comment recharger ma ligne ?', 'Depuis la rubrique Recharges, choisissez un type, indiquez le montant puis confirmez.', 'recharges'),
('Comment payer une facture ?', 'Ouvrez Factures, consultez le detail puis selectionnez une methode de paiement.', 'facturation'),
('Comment modifier mes informations ?', 'La rubrique Profil permet de mettre a jour vos informations personnelles.', 'profil'),
('Comment contacter le support ?', 'Utilisez le formulaire Assistance pour creer une reclamation suivie.', 'assistance');

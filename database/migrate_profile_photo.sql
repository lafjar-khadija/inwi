USE inwi_web;

ALTER TABLE users
ADD COLUMN profile_photo VARCHAR(255) NULL AFTER address;

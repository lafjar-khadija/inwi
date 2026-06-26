USE inwi_web;

UPDATE products
SET image_url = '/static/images/products/samsung-galaxy-a35.jpg'
WHERE brand = 'Samsung' AND name = 'Galaxy A35';

UPDATE products
SET image_url = '/static/images/products/redmi-note-13.jpg'
WHERE brand = 'Xiaomi' AND name = 'Redmi Note 13';

UPDATE products
SET image_url = '/static/images/products/lenovo-tab-m10.jpg'
WHERE brand = 'Lenovo' AND name = 'Tab M10';

UPDATE products
SET image_url = '/static/images/products/routeur-4g.jpg'
WHERE brand = 'Inwi' AND name = 'Routeur 4G';

UPDATE products
SET image_url = '/static/images/products/jbl-earbuds.jpg'
WHERE brand = 'JBL' AND name = 'Ecouteurs Bluetooth';

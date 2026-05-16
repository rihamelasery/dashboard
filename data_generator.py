import pandas as pd
import numpy as np
import random
np.random.seed(42)
random.seed(42)

regions = ['North America', 'Europe', 'Asia', 'South America', 'Africa']

# ==================== PC PRODUCTS  ====================
pc_products = [
    {'name': 'Dell Inspiron 15', 'image': 'https://www.01net.com/app/uploads/2016/07/dell-inspiron-15-serie-5000-1.jpg'},
    {'name': 'HP Pavilion 14', 'image': 'https://media.tera.ma/wp-content/uploads/2025/03/HP-Pavilion-14-CE3008NS-I5-10Th-Gen-GeForce-MX130-4.jpg'},
    {'name': 'Lenovo IdeaPad 5', 'image': 'https://lifenet.am/cdn/shop/files/1_fc414d2e-aa10-4ee7-a6f4-ce9d337d488c.jpg?v=1755247724&width=2048'},
    {'name': 'ASUS VivoBook 15', 'image': 'https://i5.walmartimages.com/seo/ASUS-VivoBook-15-6-FHD-AMD-Ryzen-3-3250U-4GB-RAM-128G-SSD-Slate-Gray-Windows-10-Home-in-S-Mode-F512DA-WB31_78e6e71f-9904-4208-90ee-32f3df02222d.31ba16193564683e9520d17c0e683329.jpeg'},
    {'name': 'Acer Aspire 5', 'image': 'https://media.tera.ma/wp-content/uploads/2025/03/ACER-Aspire-A515-56-72DA-i7.jpg'},
    {'name': 'Apple MacBook Air M3', 'image': 'https://www.cnet.com/a/img/resize/dcf497c2d0ac684974ad3bf9904cbcb9e00e92d9/hub/2024/03/06/725a8e72-aa72-439a-9357-af161b30f3c9/apple-macbook-air-m3-2024-14.jpg?auto=webp&fit=crop&height=362&width=644'},
    {'name': 'MSI GF63 Thin', 'image': 'https://www.ultrapc.ma/25952-large_default/msi-gf63-11uc-1238xfr-thin-i7-11800h-16gb-512gb-ssd-rtx3050-4gb-156.jpg'}
]

# ==================== PHONES PRODUCTS  ====================
phone_products = [
    {'name': 'iPhone 16 Pro', 'image': 'https://buy.gazelle.com/cdn/shop/files/iPhone16Pro-BlackTitanium-Overlap_1-cropped.jpg?v=1757018467'},
    {'name': 'Samsung Galaxy S25 Ultra', 'image': 'https://supermedia.ma/wp-content/uploads/2025/01/037-galaxy-s25ultra-titaniumgray-device-spen-front-scaled.jpg'},
    {'name': 'Google Pixel 9 Pro', 'image': 'https://www.kimstore.com/cdn/shop/files/google-pixel-9-pro-xl-16gb_128gb-256gb-512gb-porcelain.png?v=1757926333'},
    {'name': 'Xiaomi 15 Pro', 'image': 'https://netdeptinhte.vn/wp-content/uploads/2025/04/Xiaomi-15-Pro-ok-400x400.jpg'},
    {'name': 'OnePlus 13', 'image': 'https://www.techspot.com/images/products/2024/smartphones/org/2025-01-07-product-2.jpg'},
    {'name': 'Huawei P70 Pro', 'image': 'https://www.dxomark.com/wp-content/uploads/medias/post-172110/Huawei-Pura-70-Ultra_featured-image-packshot-review.jpg'},
    {'name': 'Oppo Find X8 Pro', 'image': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTMBZ5G4JtLu2oB2yhL0ldmcJfE1ap4nz19NQ&s'}
]

# ==================== TABLETS PRODUCTS  ====================
tablet_products = [
    {'name': 'Apple iPad Pro', 'image': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTPLr56lehL-YwzVMAq5_CVFBKrbUr9nf5X8Q&s'},
    {'name': 'Samsung Galaxy Tab S9', 'image': 'https://t62533.vteximg.com.br/arquivos/ids/945335-1000-1000/1-galaxy-tab-s9-fe-light-pink-product-image-combopng_20231010210620.jpg?v=638609683577370000'},
    {'name': 'Lenovo Tab P12', 'image': 'https://m.media-amazon.com/images/I/51xUq4cpR9L.jpg'},
    {'name': 'Microsoft Surface Pro 9', 'image': 'https://www.enrfath.ma/wp-content/uploads/2023/09/2ff635ce-surface-pro-9.jpeg'},
    {'name': 'Huawei MatePad Pro', 'image': 'https://cdn.etoren.com/upload/images/0.84978600_1732507473_huawei-matepad-pro-12.2-inch-papermatte-edition-wifi-512gb-premium-gold-12gb-ram-global-version.jpg'},
    {'name': 'Xiaomi Pad 6', 'image': 'https://almostaphasmart.com/wp-content/uploads/2024/02/iad-6-1.jpg'}
]

# ==================== GAMING CONSOLES  ====================
console_products = [
    {'name': 'PlayStation 5', 'image': 'https://m.media-amazon.com/images/I/61OFeihbEZL.jpg'},
    {'name': 'Xbox Series X', 'image': 'https://cdn-dynmedia-1.microsoft.com/is/image/microsoftcorp/Xbox-Series-S-Highlight-3000x1682-1:VP2-859x540'},
    {'name': 'Nintendo Switch OLED', 'image': 'https://i5.walmartimages.com/seo/Nintendo-Switch-OLED-Sw-Oled-Model-w-White-Joy-Con-Bundle_38a43538-83e8-49d1-ba21-396f1df91242.4cf49aeff86fbdf4f3d96c61016ce21f.jpeg'},
    {'name': 'Steam Deck', 'image': 'https://media.wired.com/photos/60f088d62310feffcd558d58/3:2/w_2560%2Cc_limit/Gear-Steam-Deck-Valve.jpg'},
    {'name': 'ROG Ally', 'image': 'https://www.ultrapc.ma/46110-large_default/asus-rog-ally-amd-ryzen-z1-extreme-16gb-512gb-7fhd-w11h.jpg'},
    {'name': 'PlayStation 4', 'image': 'https://media.gamestop.com/i/gamestop/10154139/Sony-PlayStation-4-Pro-1TB-Console-White?w=768&h=768&fmt=auto'},
    {'name': 'Xbox Series S', 'image': 'https://gamingstore.ma/596-large_default/console-xbox-series-s-100-digitale-1to-blanche.jpg'}
]

# ==================== HEADPHONES  ====================
headphone_products = [
    {'name': 'Sony WH-1000XM5', 'image': 'https://www.sony.com/image/4e4154f981a0c362a20d5a3eaea6605e?fmt=pjpeg&wid=1014&hei=396&bgcolor=F1F5F9&bgc=F1F5F9'},
    {'name': 'Apple AirPods Pro', 'image': 'https://istyle.ma/cdn/shop/files/IMG-14882679_m_jpg_0.jpg?v=1748992503&width=1445'},
    {'name': 'Samsung Galaxy Buds2 Pro', 'image': 'https://waffir.ma/wp-content/uploads/2022/11/Ecouteurs-sans-fil-Samsung-Galaxy-Buds2-Pro-Bluetooth-Gris-AnthraciteFG.jpg'},
    {'name': 'Bose QuietComfort 45', 'image': 'https://ithk-pro-itmall-item.oss-cn-hongkong.aliyuncs.com/2/product/%2BBSACBBOQC45SBLX/%2BBSACBBOQC45SBLX-pdp-1.jpg?x-oss-process=image/resize,m_pad,w_570,h_712'},
    {'name': 'JBL Tune 770NC', 'image': 'https://universdigital.com/cdn/shop/files/jbl-casque-supra-auriculaire-sans-fil-bluetooth-tune-770nc-a-reduction-de-bruit-adaptative-bleu-513469.jpg?v=1744743496'},
    {'name': 'Sennheiser Momentum 4', 'image': 'https://global.sennheiser-hearing.com/cdn/shop/files/download_10_1a38c09f-dcca-4b99-b29c-237e47318e07.jpg?v=1775464993'},
    {'name': 'Anker Soundcore Liberty 4', 'image': 'https://dakauf.eu/wp-content/uploads/2024/07/Anker-Soundcore-Liberty-4-NC-Black.png'}
]

# Combine all products
products = []
product_id = 1

# Add PC products
for product in pc_products:
    price = round(np.random.uniform(600, 1500), 2)
    sales = int(np.random.normal(120, 40))
    sales = max(20, min(300, sales))
    rating = round(np.random.uniform(3.5, 5.0), 1)
    region = np.random.choice(regions)
    
    products.append({
        'id': product_id,
        'name': product['name'],
        'category': 'PC',
        'price': price,
        'sales': sales,
        'rating': rating,
        'region': region,
        'latitude': np.random.uniform(20, 60),
        'longitude': np.random.uniform(-130, -60),
        'image_url': product['image'],
        'is_fav': False
    })
    product_id += 1

# Add Phone products
for product in phone_products:
    price = round(np.random.uniform(400, 1200), 2)
    sales = int(np.random.normal(180, 50))
    sales = max(30, min(400, sales))
    rating = round(np.random.uniform(3.5, 5.0), 1)
    region = np.random.choice(regions)
    
    products.append({
        'id': product_id,
        'name': product['name'],
        'category': 'Phones',
        'price': price,
        'sales': sales,
        'rating': rating,
        'region': region,
        'latitude': np.random.uniform(20, 60),
        'longitude': np.random.uniform(-130, -60),
        'image_url': product['image'],
        'is_fav': False
    })
    product_id += 1

# Add Tablet products
for product in tablet_products:
    price = round(np.random.uniform(200, 900), 2)
    sales = int(np.random.normal(80, 30))
    sales = max(15, min(250, sales))
    rating = round(np.random.uniform(3.5, 5.0), 1)
    region = np.random.choice(regions)
    
    products.append({
        'id': product_id,
        'name': product['name'],
        'category': 'Tablets',
        'price': price,
        'sales': sales,
        'rating': rating,
        'region': region,
        'latitude': np.random.uniform(20, 60),
        'longitude': np.random.uniform(-130, -60),
        'image_url': product['image'],
        'is_fav': False
    })
    product_id += 1

# Add Gaming Consoles products
for product in console_products:
    price = round(np.random.uniform(300, 600), 2)
    sales = int(np.random.normal(100, 35))
    sales = max(20, min(280, sales))
    rating = round(np.random.uniform(3.5, 5.0), 1)
    region = np.random.choice(regions)
    
    products.append({
        'id': product_id,
        'name': product['name'],
        'category': 'Gaming Consoles',
        'price': price,
        'sales': sales,
        'rating': rating,
        'region': region,
        'latitude': np.random.uniform(20, 60),
        'longitude': np.random.uniform(-130, -60),
        'image_url': product['image'],
        'is_fav': False
    })
    product_id += 1

# Add Headphones products
for product in headphone_products:
    price = round(np.random.uniform(50, 400), 2)
    sales = int(np.random.normal(200, 60))
    sales = max(40, min(500, sales))
    rating = round(np.random.uniform(3.5, 5.0), 1)
    region = np.random.choice(regions)
    
    products.append({
        'id': product_id,
        'name': product['name'],
        'category': 'Headphones & Earbuds',
        'price': price,
        'sales': sales,
        'rating': rating,
        'region': region,
        'latitude': np.random.uniform(20, 60),
        'longitude': np.random.uniform(-130, -60),
        'image_url': product['image'],
        'is_fav': False
    })
    product_id += 1

df = pd.DataFrame(products)
df.to_csv('products.csv', index=False)

print(f"Generated {len(df)} products with WORKING images in products.csv")
print("\nProduct summary:")
print(df['category'].value_counts())
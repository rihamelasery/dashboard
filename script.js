let products = [];
let cart = [];
let favorites = [];
let currentUser = null;
let currentCategory = null;
let searchQuery = "";
let currentPage = "dashboard";
let pendingRemoveId = null;
let chartsData = null;
let currentTheme = 'light';

// Load products from backend
async function loadData() {
    const productsRes = await fetch('/api/products');
    products = await productsRes.json();
    const kpisRes = await fetch('/api/kpis');
    const kpis = await kpisRes.json();
    updateKPIs(kpis);
    renderProducts();
}

// Load and display charts using Plotly
async function loadCharts() {
    const response = await fetch('/api/charts');
    chartsData = await response.json();
    renderChartsForTheme(currentTheme);
}

function renderChartsForTheme(theme) {
    if (!chartsData) return;
    
    const themeData = chartsData[theme];
    
    const chartSections = ['uni', 'bi', 'multi', 'temporal', 'spatial', 'stat'];
    const chartTitles = {
        uni: [
            { title: 'Price Distribution', desc: 'Shows how product prices are spread across different ranges. Most products are concentrated in certain price brackets.' },
            { title: 'Sales Distribution', desc: 'Reveals the distribution of sales volumes. Helps identify best-selling and slow-moving products.' },
            { title: 'Products by Category', desc: 'Market share breakdown - shows which product categories have the most items in inventory.' }
        ],
        bi: [
            { title: 'Price vs Sales', desc: 'Shows relationship between product price and sales volume. Helps identify optimal pricing strategy.' },
            { title: 'Sales by Category', desc: 'Compares total sales across categories. Identifies which product lines drive the most revenue.' },
            { title: 'Price by Category', desc: 'Compares price distributions across categories. Shows which categories have premium vs budget products.' }
        ],
        multi: [
            { title: 'Sales by Category & Price Tier', desc: 'Breaks down sales by both category and price segment. Reveals which price points work best per category.' },
            { title: 'Correlation Matrix', desc: 'Shows how Price, Sales, and Rating relate to each other. Positive/negative correlations indicate relationships.' },
            { title: 'Category Performance Radar', desc: 'Multi-metric comparison across categories. Higher values indicate better performance in each metric.' }
        ],
        temporal: [
            { title: '30-Day Sales Trend', desc: 'Daily sales fluctuations over time. Helps identify patterns, peaks, and troughs in demand.' },
            { title: 'Weekly Sales Pattern', desc: 'Shows which days have highest/lowest sales. Useful for staffing and inventory planning.' },
            { title: '7-Day Moving Average', desc: 'Smooths daily fluctuations to reveal underlying trends. Helps filter out random noise.' }
        ],
        spatial: [
            { title: 'Geographic Product Map', desc: 'Shows where products are distributed geographically. Bubble size indicates sales volume.' },
            { title: 'Sales by Region', desc: 'Compares total sales across global regions. Identifies strongest and weakest markets.' },
            { title: 'Regional Market Share', desc: 'Percentage breakdown of sales by region. Shows which regions contribute most to total revenue.' }
        ],
        stat: [
            { title: 'Price Boxplot', desc: '5-number summary (Min, Q1, Median, Q3, Max). Shows price spread and potential outliers.' },
            { title: 'Q-Q Plot (Normality Test)', desc: 'Tests if price data follows normal distribution. Points on the diagonal line indicate normality.' },
            { title: 'Price Density Distribution', desc: 'Smoothed histogram showing probability density of prices. Peaks indicate common price points.' }
        ]
    };
    const chartKeys = {
        uni: ['uni_price', 'uni_sales', 'uni_pie'],
        bi: ['bi_scatter', 'bi_sales_by_cat', 'bi_boxplot'],
        multi: ['multi_grouped', 'multi_heatmap', 'multi_radar'],
        temporal: ['temp_daily', 'temp_weekly', 'temp_ma'],
        spatial: ['spatial_map', 'spatial_region_bar', 'spatial_pie'],
        stat: ['stat_boxplot', 'stat_qq', 'stat_density']
    };
    
    for (let section of chartSections) {
        const grid = document.getElementById(`${section}ChartsGrid`);
        if (grid && themeData) {
            grid.innerHTML = chartKeys[section].map((key, idx) => `
                <div class="chart-card">
                    <h4> ${chartTitles[section][idx].title}</h4>
                    <div id="chart_${key}" class="plotly-chart" style="width:100%; min-height:400px;"></div>
                    <p>${chartTitles[section][idx].desc}</p>
                </div>
            `).join('');
            
            // Render each chart with Plotly
            chartKeys[section].forEach((key) => {
                if (themeData[key]) {
                    const chartData = JSON.parse(themeData[key]);
                    Plotly.newPlot(`chart_${key}`, chartData.data, chartData.layout, {
                        responsive: true,
                        displayModeBar: false,
                        scrollZoom: false
                    });
                }
            });
        }
    }
}

function updateKPIs(kpis) {
    let cartRevenue = cart.reduce((sum, id) => {
        let p = products.find(pr => pr.id === id);
        return sum + (p ? p.price : 0);
    }, 0);
    
    document.getElementById('kpiContainer').innerHTML = `
        <div class="kpi-card"><h3> Cart Revenue</h3><p style="font-size:2rem">$${cartRevenue.toFixed(2)}</p></div>
        <div class="kpi-card"><h3> Total Products</h3><p style="font-size:2rem">${kpis.total_products}</p></div>
        <div class="kpi-card"><h3> Avg Price</h3><p style="font-size:2rem">$${kpis.avg_price}</p></div>
        <div class="kpi-card"><h3> Total Sales</h3><p style="font-size:2rem">${kpis.total_sales.toLocaleString()}</p></div>
    `;
}

// FIXED: renderProducts function with proper filtering
function renderProducts() {
    let filtered = products.filter(p => {
        // Apply category filter
        if (currentCategory && p.category !== currentCategory) return false;
        // Apply search filter
        if (searchQuery && !p.name.toLowerCase().includes(searchQuery.toLowerCase())) return false;
        return true;
    });
    
    const productsGrid = document.getElementById('productsGrid');
    if (!productsGrid) return;
    
    if (filtered.length === 0) {
        productsGrid.innerHTML = '<div style="padding: 40px; text-align: center; width: 100%;">✨ No products found matching your criteria</div>';
        return;
    }
    
    productsGrid.innerHTML = filtered.map(p => `
        <div class="product-card">
            <div class="product-img" style="background-image: url('${p.image_url}');"></div>
            <div class="product-info">
                <div class="product-name">${p.name}</div>
                <div class="price">$${p.price.toFixed(2)}</div>
                <div class="card-actions">
                    <button class="add-to-cart ${cart.includes(p.id) ? 'in-cart' : ''}" data-id="${p.id}">
                        <i class="fas fa-shopping-cart" style="color: ${cart.includes(p.id) ? 'var(--cart-icon-active)' : 'var(--cart-icon-default)'}"></i>
                    </button>
                    <button class="toggle-fav" data-id="${p.id}">
                        <i class="fas fa-heart" style="color: ${favorites.includes(p.id) ? '#f43f5e' : 'gray'}"></i>
                    </button>
                </div>
            </div>
        </div>
    `).join('');
    
    attachProductEvents();
}

function attachProductEvents() {
    document.querySelectorAll('.add-to-cart').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.stopPropagation();
            let id = parseInt(btn.dataset.id);
            if (!cart.includes(id)) cart.push(id);
            renderCart();
            fetch('/api/kpis').then(r => r.json()).then(kpis => updateKPIs(kpis));
            renderProducts(); // Refresh products to update cart icon color
        });
    });
    
    document.querySelectorAll('.toggle-fav').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.stopPropagation();
            let id = parseInt(btn.dataset.id);
            if (favorites.includes(id)) {
                favorites = favorites.filter(f => f !== id);
            } else {
                favorites.push(id);
            }
            renderProducts();
            renderFavorites();
        });
    });
}

function renderCart() {
    const cartProducts = products.filter(p => cart.includes(p.id));
    const cartGrid = document.getElementById('cartGrid');
    if (!cartGrid) return;
    
    if (cartProducts.length === 0) {
        cartGrid.innerHTML = '<div style="padding: 40px; text-align: center; width: 100%;"> Your cart is empty</div>';
        document.getElementById('cartTotal').innerHTML = ' TOTAL PRICE: $0';
        return;
    }
    
    cartGrid.innerHTML = cartProducts.map(p => `
        <div class="product-card">
            <div class="product-img" style="background-image: url('${p.image_url}');"></div>
            <div class="product-info">
                <div class="product-name">${p.name}</div>
                <div class="price">$${p.price.toFixed(2)}</div>
                <button class="remove-from-cart" data-id="${p.id}"><i class="fas fa-trash-alt"></i></button>
            </div>
        </div>
    `).join('');
    
    const total = cartProducts.reduce((sum, p) => sum + p.price, 0);
    document.getElementById('cartTotal').innerHTML = ` TOTAL PRICE: $${total.toFixed(2)}`;
    
    document.querySelectorAll('.remove-from-cart').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.stopPropagation();
            pendingRemoveId = parseInt(btn.dataset.id);
            document.getElementById('confirmModal').style.display = 'flex';
        });
    });
}

function renderFavorites() {
    const favProducts = products.filter(p => favorites.includes(p.id));
    const favGrid = document.getElementById('favoritesGrid');
    if (!favGrid) return;
    
    if (favProducts.length === 0) {
        favGrid.innerHTML = '<div style="padding: 40px; text-align: center; width: 100%;"> No favorites yet. Add some products to your favorites!</div>';
        return;
    }
    
    favGrid.innerHTML = favProducts.map(p => `
        <div class="product-card">
            <div class="product-img" style="background-image: url('${p.image_url}');"></div>
            <div class="product-info">
                <div class="product-name">${p.name}</div>
                <div class="price">$${p.price.toFixed(2)}</div>
                <button class="remove-fav" data-id="${p.id}"><i class="fas fa-times-circle"></i></button>
            </div>
        </div>
    `).join('');
    
    document.querySelectorAll('.remove-fav').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.stopPropagation();
            let id = parseInt(btn.dataset.id);
            favorites = favorites.filter(f => f !== id);
            renderFavorites();
            renderProducts();
        });
    });
}

function removeFromCart(id) {
    cart = cart.filter(c => c !== id);
    renderCart();
    fetch('/api/kpis').then(r => r.json()).then(kpis => updateKPIs(kpis));
    renderProducts(); // Refresh products to update cart icon color
    document.getElementById('confirmModal').style.display = 'none';
}

// FIXED: Navigation - properly handle page changes and re-render
function setPage(page) {
    currentPage = page;
    
    // Hide all pages
    document.querySelectorAll('.page').forEach(p => {
        p.classList.remove('active-page');
    });
    
    // Show selected page
    const activePage = document.getElementById(`${page}Page`);
    if (activePage) {
        activePage.classList.add('active-page');
    }
    
    // Render the appropriate content based on page
    if (page === 'products') {
        renderProducts();
    } else if (page === 'cart') {
        renderCart();
    } else if (page === 'favorites') {
        renderFavorites();
    } else if (page === 'dashboard') {
        // Dashboard already has charts loaded
        if (chartsData) {
            renderChartsForTheme(currentTheme);
        }
        updateKPIs(computeKPIsFromBackend());
    }
}

// Helper function to get KPIs from backend
async function computeKPIsFromBackend() {
    const response = await fetch('/api/kpis');
    return await response.json();
}

// FIXED: Reset category filter function
function resetCategoryFilter() {
    currentCategory = null;
    if (currentPage === 'products') {
        renderProducts();
    }
}

// Navigation event listeners
document.querySelectorAll('.nav-item[data-page]').forEach(el => {
    el.addEventListener('click', () => {
        const page = el.dataset.page;
        setPage(page);
    });
});

// FIXED: "All Products" button - resets category filter AND navigates to products page
const allProductsBtn = document.getElementById('allProductsBtn');
if (allProductsBtn) {
    allProductsBtn.addEventListener('click', () => {
        currentCategory = null;
        setPage('products');
    });
}

// Category filter listeners
document.querySelectorAll('.sub-cat').forEach(el => {
    el.addEventListener('click', () => {
        currentCategory = el.dataset.cat;
        setPage('products');
    });
});

// Search input listener
document.getElementById('searchInput').addEventListener('input', (e) => {
    searchQuery = e.target.value;
    if (currentPage === 'products') {
        renderProducts();
    }
});

// Theme toggle with chart update
document.getElementById('themeToggle').addEventListener('click', () => {
    document.body.classList.toggle('dark');
    currentTheme = document.body.classList.contains('dark') ? 'dark' : 'light';
    if (currentPage === 'dashboard') {
        renderChartsForTheme(currentTheme);
    }
});

// Modal confirmation
document.getElementById('modalConfirmYes').onclick = () => {
    if (pendingRemoveId) removeFromCart(pendingRemoveId);
    pendingRemoveId = null;
    document.getElementById('confirmModal').style.display = 'none';
};

document.getElementById('modalConfirmNo').onclick = () => {
    pendingRemoveId = null;
    document.getElementById('confirmModal').style.display = 'none';
};

// Rating System
let serviceRatings = JSON.parse(localStorage.getItem('serviceRatings')) || [];

function updateGlobalRatingDisplay() {
    if (serviceRatings.length === 0) {
        document.getElementById('globalStars').innerHTML = '☆☆☆☆☆';
        document.getElementById('globalRatingText').innerText = '0.0 (0 votes)';
        return;
    }
    const avg = serviceRatings.reduce((a, b) => a + b, 0) / serviceRatings.length;
    const fullStars = Math.floor(avg);
    let starsHtml = '';
    for (let i = 1; i <= 5; i++) starsHtml += i <= fullStars ? '★' : '☆';
    document.getElementById('globalStars').innerHTML = starsHtml;
    document.getElementById('globalRatingText').innerHTML = `${avg.toFixed(1)} (${serviceRatings.length} votes)`;
}

// Setup star rating click handlers
function setupStarRating() {
    const stars = document.querySelectorAll('#serviceStars .star-rating');
    stars.forEach(star => {
        star.removeEventListener('click', star._listener);
        star._listener = function() {
            const rating = parseInt(this.dataset.rating);
            serviceRatings.push(rating);
            localStorage.setItem('serviceRatings', JSON.stringify(serviceRatings));
            updateGlobalRatingDisplay();
            stars.forEach((s, idx) => {
                if (idx < rating) s.classList.add('active');
                else s.classList.remove('active');
            });
            const msg = document.createElement('div');
            msg.style.cssText = 'margin-top:10px;font-size:12px;color:var(--accent);';
            msg.innerText = 'Thank you for your rating! 🙏';
            document.querySelector('#serviceStars').after(msg);
            setTimeout(() => msg.remove(), 3000);
        };
        star.addEventListener('click', star._listener);
    });
}

// Login Modal
const loginModal = document.createElement('div');
loginModal.className = 'modal';
loginModal.id = 'loginModal';
loginModal.innerHTML = `<div class="modal-content"><i class="fas fa-user-circle"></i><h3>Login</h3><input type="text" id="loginUsername" placeholder="Username" style="padding:10px;margin:12px 0;width:100%;border-radius:40px;"><button id="doLoginBtn" style="background:var(--accent);padding:8px;border-radius:40px;color:white">Login</button><button id="closeLoginModal" style="margin-top:10px;">Cancel</button></div>`;
document.body.appendChild(loginModal);

document.getElementById('loginNavBtn').addEventListener('click', () => {
    if (currentUser) {
        currentUser = null;
        document.getElementById('profileName').innerText = 'Guest';
        document.getElementById('loginText').innerText = 'Login';
    } else {
        loginModal.style.display = 'flex';
    }
});

document.getElementById('doLoginBtn')?.addEventListener('click', () => {
    let name = document.getElementById('loginUsername').value.trim();
    if (name) {
        currentUser = name;
        document.getElementById('profileName').innerText = name;
        document.getElementById('loginText').innerText = 'Logout';
    }
    loginModal.style.display = 'none';
});

document.getElementById('closeLoginModal')?.addEventListener('click', () => {
    loginModal.style.display = 'none';
});

// Initialize everything
updateGlobalRatingDisplay();
setupStarRating();
loadData();
loadCharts();

// Set initial page
setPage('dashboard');
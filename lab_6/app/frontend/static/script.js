// API Base URL
const API_BASE = '/api';

// Global state
let currentUser = null;

// DOM Elements
const authScreen = document.getElementById('authScreen');
const appScreen = document.getElementById('appScreen');
const loginForm = document.getElementById('loginForm');
const registerForm = document.getElementById('registerForm');
const showRegisterBtn = document.getElementById('showRegister');
const showLoginBtn = document.getElementById('showLogin');

// App elements
const refreshBtn = document.getElementById('refreshBtn');
const preferencesBtn = document.getElementById('preferencesBtn');
const logoutBtn = document.getElementById('logoutBtn');
const currentCityEl = document.getElementById('currentCity');
const changeCityBtn = document.getElementById('changeCityBtn');
const cityChangeForm = document.getElementById('cityChangeForm');
const saveCityBtn = document.getElementById('saveCityBtn');
const cancelCityBtn = document.getElementById('cancelCityBtn');
const cityInput = document.getElementById('cityInput');

const weatherContent = document.getElementById('weatherContent');
const activitiesContent = document.getElementById('activitiesContent');
const statsContent = document.getElementById('statsContent');
const historyContent = document.getElementById('historyContent');
const preferencesModal = document.getElementById('preferencesModal');
const closeModal = document.getElementById('closeModal');
const savePreferencesBtn = document.getElementById('savePreferencesBtn');
const userGreeting = document.getElementById('userGreeting');

// ============================================================================
// Toast Notifications
// ============================================================================

function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icons = {
        success: '✅',
        error: '❌',
        info: 'ℹ️'
    };
    
    toast.innerHTML = `
        <span class="toast-icon">${icons[type]}</span>
        <span class="toast-message">${message}</span>
    `;
    
    const container = document.getElementById('toastContainer');
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'toastSlideIn 0.3s ease reverse';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// ============================================================================
// Authentication
// ============================================================================

// Switch between login and register
showRegisterBtn.addEventListener('click', (e) => {
    e.preventDefault();
    loginForm.style.display = 'none';
    registerForm.style.display = 'block';
});

showLoginBtn.addEventListener('click', (e) => {
    e.preventDefault();
    registerForm.style.display = 'none';
    loginForm.style.display = 'block';
});

// Register
document.getElementById('registerFormElement').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const name = document.getElementById('registerName').value.trim();
    const email = document.getElementById('registerEmail').value.trim();
    const city = document.getElementById('registerCity').value.trim();
    
    if (!name || !email || !city) {
        showToast('Заповніть всі поля', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/auth/register`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            credentials: 'include',
            body: JSON.stringify({ name, email, city })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showToast('Реєстрація успішна!', 'success');
            currentUser = data.user;
            showApp();
        } else {
            showToast(data.detail || 'Помилка реєстрації', 'error');
        }
    } catch (error) {
        console.error('Registration error:', error);
        showToast('Помилка зєднання', 'error');
    }
});

// Login
document.getElementById('loginFormElement').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const email = document.getElementById('loginEmail').value.trim();
    
    if (!email) {
        showToast('Введіть email', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/auth/login`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            credentials: 'include',
            body: JSON.stringify({ email })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showToast('Вхід успішний!', 'success');
            currentUser = data.user;
            showApp();
        } else {
            showToast(data.detail || 'Користувача не знайдено', 'error');
        }
    } catch (error) {
        console.error('Login error:', error);
        showToast('Помилка зєднання', 'error');
    }
});

// Logout
logoutBtn.addEventListener('click', async () => {
    try {
        await fetch(`${API_BASE}/auth/logout`, {
            method: 'POST',
            credentials: 'include'
        });
        
        currentUser = null;
        showAuth();
        showToast('Ви вийшли з системи', 'info');
    } catch (error) {
        console.error('Logout error:', error);
    }
});

// Check if user is logged in
async function checkAuth() {
    try {
        const response = await fetch(`${API_BASE}/auth/me`, {
            credentials: 'include'
        });
        
        const data = await response.json();
        
        if (data.user) {
            currentUser = data.user;
            showApp();
        } else {
            showAuth();
        }
    } catch (error) {
        console.error('Auth check error:', error);
        showAuth();
    }
}

function showAuth() {
    authScreen.style.display = 'flex';
    appScreen.style.display = 'none';
}

function showApp() {
    authScreen.style.display = 'none';
    appScreen.style.display = 'block';
    
    // Update UI with user info
    userGreeting.textContent = `Вітаємо, ${currentUser.name}!`;
    currentCityEl.textContent = currentUser.city;
    
    // Load data
    initialize();
}

// ============================================================================
// City Management
// ============================================================================

changeCityBtn.addEventListener('click', () => {
    cityChangeForm.style.display = 'block';
    cityInput.value = '';
    cityInput.focus();
});

cancelCityBtn.addEventListener('click', () => {
    cityChangeForm.style.display = 'none';
});

saveCityBtn.addEventListener('click', async () => {
    const newCity = cityInput.value.trim();
    
    if (!newCity) {
        showToast('Введіть назву міста', 'error');
        return;
    }
    
    saveCityBtn.disabled = true;
    saveCityBtn.textContent = 'Збереження...';
    
    try {
        const response = await fetch(`${API_BASE}/city/update?city=${encodeURIComponent(newCity)}`, {
            method: 'POST',
            credentials: 'include'
        });
        
        if (response.ok) {
            currentUser.city = newCity;
            currentCityEl.textContent = newCity;
            cityChangeForm.style.display = 'none';
            showToast(`Місто змінено на ${newCity}`, 'success');
            
            // Reload data for new city
            setTimeout(() => {
                fetchCurrentPlan();
                fetchStats();
                fetchHistory();
            }, 1000);
        } else {
            const data = await response.json();
            showToast(data.detail || 'Помилка зміни міста', 'error');
        }
    } catch (error) {
        console.error('City update error:', error);
        showToast('Помилка зєднання', 'error');
    } finally {
        saveCityBtn.disabled = false;
        saveCityBtn.textContent = 'Зберегти';
    }
});

// ============================================================================
// Weather & Plan
// ============================================================================

function getWeatherIcon(condition) {
    const icons = {
        'Clear': '☀️',
        'Clouds': '☁️',
        'Rain': '🌧️',
        'Drizzle': '🌦️',
        'Snow': '❄️',
        'Thunderstorm': '⛈️',
        'Mist': '🌫️',
        'Fog': '🌫️'
    };
    return icons[condition] || '🌤️';
}

function getActivityIcon(type) {
    const icons = {
        'outdoor': '🌳',
        'indoor': '🏠',
        'sport': '🏃',
        'productive': '📚',
        'relaxation': '😌',
        'social': '👥',
        'cultural': '🎭'
    };
    return icons[type] || '📋';
}

async function fetchCurrentPlan() {
    try {
        const response = await fetch(`${API_BASE}/plan/current`, {
            credentials: 'include'
        });
        
        const data = await response.json();
        
        if (data.plan) {
            displayWeather(data.plan.weather, data.plan.location);
            displayActivities(data.plan.activities);
        } else {
            weatherContent.innerHTML = `
                <div class="empty-state">
                    <div class="empty-state-icon">🌤️</div>
                    <p class="empty-state-text">Погода ще не завантажена. Натисніть "Оновити погоду"</p>
                </div>
            `;
            activitiesContent.innerHTML = `
                <div class="empty-state">
                    <div class="empty-state-icon">📋</div>
                    <p class="empty-state-text">Немає активностей</p>
                </div>
            `;
        }
    } catch (error) {
        console.error('Error fetching plan:', error);
        showToast('Помилка завантаження плану', 'error');
    }
}

function displayWeather(weather, location) {
    const icon = getWeatherIcon(weather.condition);
    
    weatherContent.innerHTML = `
        <div class="weather-main">
            <div class="weather-icon">${icon}</div>
            <div class="weather-info">
                <h3>${weather.temperature.toFixed(1)}°C</h3>
                <p>${weather.condition}</p>
                <p style="font-size: 0.875rem; opacity: 0.8;">${location}</p>
            </div>
        </div>
        <div class="weather-details">
            ${weather.humidity ? `
                <div class="weather-detail">
                    <div class="weather-detail-label">Вологість</div>
                    <div class="weather-detail-value">${weather.humidity}%</div>
                </div>
            ` : ''}
            ${weather.wind_speed ? `
                <div class="weather-detail">
                    <div class="weather-detail-label">Вітер</div>
                    <div class="weather-detail-value">${weather.wind_speed.toFixed(1)} м/с</div>
                </div>
            ` : ''}
            ${weather.description ? `
                <div class="weather-detail">
                    <div class="weather-detail-label">Опис</div>
                    <div class="weather-detail-value" style="font-size: 0.875rem;">${weather.description}</div>
                </div>
            ` : ''}
        </div>
    `;
}

function displayActivities(activities) {
    if (!activities || activities.length === 0) {
        activitiesContent.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">📋</div>
                <p class="empty-state-text">Немає активностей</p>
            </div>
        `;
        return;
    }
    
    activitiesContent.innerHTML = activities.map(activity => {
        const icon = getActivityIcon(activity.type);
        const stars = '⭐'.repeat(activity.priority);
        
        return `
            <div class="activity-item">
                <div class="activity-header">
                    <div class="activity-name">${icon} ${activity.name}</div>
                    <div class="activity-priority">${stars}</div>
                </div>
                ${activity.description ? `<p style="font-size: 0.875rem; opacity: 0.8; margin-bottom: 0.5rem;">${activity.description}</p>` : ''}
                <div class="activity-meta">
                    <span class="activity-type">${activity.type}</span>
                    ${activity.duration_minutes ? `<span>⏱️ ${activity.duration_minutes} хв</span>` : ''}
                </div>
            </div>
        `;
    }).join('');
}

async function refreshWeather() {
    refreshBtn.disabled = true;
    refreshBtn.innerHTML = '<span class="btn-icon">⏳</span> Оновлення...';
    
    try {
        const response = await fetch(`${API_BASE}/weather/update`, {
            method: 'POST',
            credentials: 'include'
        });
        
        if (response.ok) {
            showToast('Погода оновлена успішно!', 'success');
            
            setTimeout(async () => {
                await fetchCurrentPlan();
                await fetchStats();
                await fetchHistory();
            }, 1500);
        } else {
            const data = await response.json();
            showToast(data.detail || 'Помилка оновлення погоди', 'error');
        }
    } catch (error) {
        console.error('Error refreshing weather:', error);
        showToast('Помилка зєднання', 'error');
    } finally {
        refreshBtn.disabled = false;
        refreshBtn.innerHTML = '<span class="btn-icon">🔄</span> Оновити погоду';
    }
}

// ============================================================================
// Statistics
// ============================================================================

async function fetchStats() {
    try {
        const response = await fetch(`${API_BASE}/stats`, {
            credentials: 'include'
        });
        
        const data = await response.json();
        
        if (data.stats === null) {
            statsContent.innerHTML = `
                <div class="empty-state">
                    <div class="empty-state-icon">📊</div>
                    <p class="empty-state-text">Немає даних для статистики</p>
                </div>
            `;
            return;
        }
        
        displayStats(data);
    } catch (error) {
        console.error('Error fetching stats:', error);
        statsContent.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">❌</div>
                <p class="empty-state-text">Помилка завантаження статистики</p>
            </div>
        `;
    }
}

function displayStats(data) {
    const weatherConditions = data.weather_conditions || {};
    const activityTypes = data.activity_types || {};
    
    const weatherChart = Object.entries(weatherConditions)
        .map(([condition, count]) => `
            <div class="chart-bar">
                <span class="chart-label">${getWeatherIcon(condition)} ${condition}</span>
                <span class="chart-value">${count}</span>
            </div>
        `).join('');
    
    const activityChart = Object.entries(activityTypes)
        .map(([type, count]) => `
            <div class="chart-bar">
                <span class="chart-label">${getActivityIcon(type)} ${type}</span>
                <span class="chart-value">${count}</span>
            </div>
        `).join('');
    
    statsContent.innerHTML = `
        <div class="stat-box">
            <div class="stat-label">Всього планів</div>
            <div class="stat-value">${data.total_plans}</div>
        </div>
        <div class="stat-box" style="grid-column: span 2;">
            <div class="stat-label">Погодні умови</div>
            <div class="stat-chart">
                ${weatherChart}
            </div>
        </div>
        <div class="stat-box" style="grid-column: span 2;">
            <div class="stat-label">Типи активностей</div>
            <div class="stat-chart">
                ${activityChart}
            </div>
        </div>
    `;
}

// ============================================================================
// History
// ============================================================================

async function fetchHistory() {
    try {
        const response = await fetch(`${API_BASE}/plan/history?limit=10`, {
            credentials: 'include'
        });
        
        const data = await response.json();
        
        if (!data.plans || data.plans.length === 0) {
            historyContent.innerHTML = `
                <div class="empty-state">
                    <div class="empty-state-icon">📜</div>
                    <p class="empty-state-text">Історія порожня</p>
                </div>
            `;
            return;
        }
        
        displayHistory(data.plans);
    } catch (error) {
        console.error('Error fetching history:', error);
        historyContent.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">❌</div>
                <p class="empty-state-text">Помилка завантаження історії</p>
            </div>
        `;
    }
}

function displayHistory(plans) {
    historyContent.innerHTML = plans.map(plan => {
        const date = new Date(plan.date);
        const dateStr = date.toLocaleDateString('uk-UA', { 
            day: 'numeric', 
            month: 'long', 
            year: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
        
        const weather = plan.weather;
        const icon = getWeatherIcon(weather.condition);
        const activities = plan.activities.slice(0, 3).map(a => a.name).join(', ');
        const moreCount = plan.activities.length > 3 ? ` +${plan.activities.length - 3}` : '';
        
        return `
            <div class="history-item">
                <div class="history-header">
                    <div class="history-date">${dateStr}</div>
                    <div class="history-weather">${icon} ${weather.condition}, ${weather.temperature.toFixed(1)}°C</div>
                </div>
                <div class="history-activities">${activities}${moreCount}</div>
            </div>
        `;
    }).join('');
}

// ============================================================================
// Preferences
// ============================================================================

async function loadPreferences() {
    try {
        const response = await fetch(`${API_BASE}/preferences`, {
            credentials: 'include'
        });
        
        const data = await response.json();
        
        if (data.preferences) {
            const prefs = data.preferences;
            
            document.querySelectorAll('input[name="preferred"]').forEach(checkbox => {
                checkbox.checked = (prefs.preferred_types || []).includes(checkbox.value);
            });
            
            document.querySelectorAll('input[name="avoid"]').forEach(checkbox => {
                checkbox.checked = (prefs.avoid_types || []).includes(checkbox.value);
            });
            
            document.getElementById('intensitySelect').value = prefs.intensity_level || 'moderate';
            document.getElementById('weekendMode').checked = prefs.weekend_mode || false;
        }
    } catch (error) {
        console.error('Error loading preferences:', error);
    }
}

async function savePreferences() {
    const preferredTypes = Array.from(document.querySelectorAll('input[name="preferred"]:checked'))
        .map(cb => cb.value);
    
    const avoidTypes = Array.from(document.querySelectorAll('input[name="avoid"]:checked'))
        .map(cb => cb.value);
    
    const intensity = document.getElementById('intensitySelect').value;
    const weekendMode = document.getElementById('weekendMode').checked;
    
    const preferences = {
        user_id: currentUser.user_id,
        preferred_types: preferredTypes,
        avoid_types: avoidTypes,
        working_hours: { start: 9, end: 17 },
        weekend_mode: weekendMode,
        intensity_level: intensity
    };
    
    savePreferencesBtn.disabled = true;
    savePreferencesBtn.textContent = 'Збереження...';
    
    try {
        const response = await fetch(`${API_BASE}/preferences`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            credentials: 'include',
            body: JSON.stringify(preferences)
        });
        
        if (response.ok) {
            showToast('Налаштування збережено!', 'success');
            preferencesModal.classList.remove('active');
            
            setTimeout(async () => {
                await fetchCurrentPlan();
            }, 1000);
        } else {
            const data = await response.json();
            showToast(data.detail || 'Помилка збереження', 'error');
        }
    } catch (error) {
        console.error('Error saving preferences:', error);
        showToast('Помилка зєднання', 'error');
    } finally {
        savePreferencesBtn.disabled = false;
        savePreferencesBtn.textContent = 'Зберегти налаштування';
    }
}

// ============================================================================
// Event Listeners
// ============================================================================

refreshBtn.addEventListener('click', refreshWeather);

preferencesBtn.addEventListener('click', () => {
    preferencesModal.classList.add('active');
    loadPreferences();
});

closeModal.addEventListener('click', () => {
    preferencesModal.classList.remove('active');
});

preferencesModal.addEventListener('click', (e) => {
    if (e.target === preferencesModal) {
        preferencesModal.classList.remove('active');
    }
});

savePreferencesBtn.addEventListener('click', savePreferences);

// ============================================================================
// Initialization
// ============================================================================

async function initialize() {
    console.log('🌿 Initializing Smart Day Planner...');
    
    await fetchCurrentPlan();
    await fetchStats();
    await fetchHistory();
    
    console.log(' Initialization complete');
}

// Auto-refresh every 5 minutes
setInterval(() => {
    if (currentUser) {
        console.log('🔄 Auto-refreshing data...');
        fetchCurrentPlan();
        fetchStats();
        fetchHistory();
    }
}, 5 * 60 * 1000);

// Check auth on page load
document.addEventListener('DOMContentLoaded', () => {
    checkAuth();
});
// Dashboard functionality

document.addEventListener('DOMContentLoaded', function() {
    // Require authentication
    if (!requireAuth()) return;
    
    // Display user info and setup logout
    displayUserInfo();
    setupLogoutButton();
    
    // Load dashboard statistics
    loadDashboardStats();
});

/**
 * Load and display dashboard statistics
 */
async function loadDashboardStats() {
    try {
        const stats = await employeeAPI.getStats();
        
        // Update total employees
        document.getElementById('totalEmployees').textContent = stats.total_employees || 0;
        
        // Update average salary
        const avgSalary = stats.average_salary || 0;
        document.getElementById('avgSalary').textContent = `$${avgSalary.toLocaleString()}`;
        
        // Update recent hires
        document.getElementById('recentHires').textContent = stats.recent_hires || 0;
        
        // Update department count
        const departmentCount = stats.by_department ? stats.by_department.length : 0;
        document.getElementById('departmentCount').textContent = departmentCount;
        
        // Display department chart
        displayDepartmentChart(stats.by_department || []);
        
        // Display role chart
        displayRoleChart(stats.by_role || []);
        
    } catch (error) {
        console.error('Error loading dashboard stats:', error);
        alert('Failed to load dashboard statistics');
    }
}

/**
 * Display department distribution chart
 */
function displayDepartmentChart(departmentData) {
    const chartContainer = document.getElementById('departmentChart');
    chartContainer.innerHTML = '';
    
    if (departmentData.length === 0) {
        chartContainer.innerHTML = '<p class="chart-empty">No data available</p>';
        return;
    }
    
    departmentData.forEach(item => {
        const chartItem = document.createElement('div');
        chartItem.className = 'chart-item';
        chartItem.innerHTML = `
            <span class="chart-label">${item.department}</span>
            <span class="chart-value">${item.count} employee${item.count !== 1 ? 's' : ''}</span>
        `;
        chartContainer.appendChild(chartItem);
    });
}

/**
 * Display role distribution chart
 */
function displayRoleChart(roleData) {
    const chartContainer = document.getElementById('roleChart');
    chartContainer.innerHTML = '';
    
    if (roleData.length === 0) {
        chartContainer.innerHTML = '<p class="chart-empty">No data available</p>';
        return;
    }
    
    roleData.forEach(item => {
        const chartItem = document.createElement('div');
        chartItem.className = 'chart-item';
        chartItem.innerHTML = `
            <span class="chart-label">${item.role}</span>
            <span class="chart-value">${item.count} employee${item.count !== 1 ? 's' : ''}</span>
        `;
        chartContainer.appendChild(chartItem);
    });
}

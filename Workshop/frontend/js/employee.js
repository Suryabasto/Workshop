// Employee management functionality

let currentEmployeeId = null;
let deleteEmployeeId = null;

document.addEventListener('DOMContentLoaded', function() {
    // Require authentication
    if (!requireAuth()) return;
    
    // Display user info and setup logout
    displayUserInfo();
    setupLogoutButton();
    
    // Setup event listeners
    setupEventListeners();
    
    // Load employees
    loadEmployees();
});

/**
 * Setup all event listeners
 */
function setupEventListeners() {
    // Add employee button
    document.getElementById('addEmployeeBtn').addEventListener('click', () => {
        openEmployeeModal();
    });
    
    // Search input
    document.getElementById('searchInput').addEventListener('input', debounce(loadEmployees, 500));
    
    // Filter selects
    document.getElementById('departmentFilter').addEventListener('change', loadEmployees);
    document.getElementById('roleFilter').addEventListener('change', loadEmployees);
    
    // Reset filters
    document.getElementById('resetFiltersBtn').addEventListener('click', resetFilters);
    
    // Modal close buttons
    document.getElementById('closeModal').addEventListener('click', closeEmployeeModal);
    document.getElementById('cancelBtn').addEventListener('click', closeEmployeeModal);
    
    // Employee form submit
    document.getElementById('employeeForm').addEventListener('submit', handleFormSubmit);
    
    // Delete modal buttons
    document.getElementById('closeDeleteModal').addEventListener('click', closeDeleteModal);
    document.getElementById('cancelDeleteBtn').addEventListener('click', closeDeleteModal);
    document.getElementById('confirmDeleteBtn').addEventListener('click', confirmDelete);
}

/**
 * Load employees with optional filters
 */
async function loadEmployees() {
    const searchInput = document.getElementById('searchInput').value.trim();
    const department = document.getElementById('departmentFilter').value;
    const role = document.getElementById('roleFilter').value;
    
    const params = {};
    if (searchInput) params.search = searchInput;
    if (department) params.department = department;
    if (role) params.role = role;
    
    try {
        const response = await employeeAPI.getAll(params);
        const employees = response.employees || [];
        
        // Update employee count
        document.getElementById('employeeCount').textContent = response.count || 0;
        
        // Populate filters
        populateFilters(employees);
        
        // Display employees in table
        displayEmployees(employees);
        
    } catch (error) {
        console.error('Error loading employees:', error);
        showError('Failed to load employees');
    }
}

/**
 * Display employees in table
 */
function displayEmployees(employees) {
    const tableBody = document.getElementById('employeeTableBody');
    
    if (employees.length === 0) {
        tableBody.innerHTML = '<tr><td colspan="8" class="loading">No employees found</td></tr>';
        return;
    }
    
    tableBody.innerHTML = employees.map(emp => `
        <tr>
            <td>${emp.id}</td>
            <td>${escapeHtml(emp.name)}</td>
            <td>${escapeHtml(emp.email)}</td>
            <td>${escapeHtml(emp.department)}</td>
            <td>${escapeHtml(emp.role)}</td>
            <td>${formatDate(emp.hire_date)}</td>
            <td>$${parseFloat(emp.salary).toLocaleString()}</td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn-primary btn-icon" onclick="editEmployee(${emp.id})">Edit</button>
                    <button class="btn btn-danger btn-icon" onclick="deleteEmployee(${emp.id})">Delete</button>
                </div>
            </td>
        </tr>
    `).join('');
}

/**
 * Populate department and role filters
 */
function populateFilters(employees) {
    const departments = [...new Set(employees.map(e => e.department))].sort();
    const roles = [...new Set(employees.map(e => e.role))].sort();
    
    const departmentFilter = document.getElementById('departmentFilter');
    const roleFilter = document.getElementById('roleFilter');
    
    const currentDept = departmentFilter.value;
    const currentRole = roleFilter.value;
    
    // Populate departments
    departmentFilter.innerHTML = '<option value="">All Departments</option>' +
        departments.map(d => `<option value="${escapeHtml(d)}">${escapeHtml(d)}</option>`).join('');
    departmentFilter.value = currentDept;
    
    // Populate roles
    roleFilter.innerHTML = '<option value="">All Roles</option>' +
        roles.map(r => `<option value="${escapeHtml(r)}">${escapeHtml(r)}</option>`).join('');
    roleFilter.value = currentRole;
}

/**
 * Reset all filters
 */
function resetFilters() {
    document.getElementById('searchInput').value = '';
    document.getElementById('departmentFilter').value = '';
    document.getElementById('roleFilter').value = '';
    loadEmployees();
}

/**
 * Open employee modal for adding or editing
 */
function openEmployeeModal(employee = null) {
    const modal = document.getElementById('employeeModal');
    const modalTitle = document.getElementById('modalTitle');
    const form = document.getElementById('employeeForm');
    
    form.reset();
    document.getElementById('formErrorMessage').style.display = 'none';
    
    if (employee) {
        // Edit mode
        modalTitle.textContent = 'Edit Employee';
        currentEmployeeId = employee.id;
        
        document.getElementById('employeeId').value = employee.id;
        document.getElementById('employeeName').value = employee.name;
        document.getElementById('employeeEmail').value = employee.email;
        document.getElementById('employeeDepartment').value = employee.department;
        document.getElementById('employeeRole').value = employee.role;
        document.getElementById('employeeHireDate').value = employee.hire_date;
        document.getElementById('employeeSalary').value = employee.salary;
    } else {
        // Add mode
        modalTitle.textContent = 'Add Employee';
        currentEmployeeId = null;
    }
    
    modal.style.display = 'flex';
}

/**
 * Close employee modal
 */
function closeEmployeeModal() {
    document.getElementById('employeeModal').style.display = 'none';
    currentEmployeeId = null;
}

/**
 * Handle form submission
 */
async function handleFormSubmit(e) {
    e.preventDefault();
    
    const formData = {
        name: document.getElementById('employeeName').value.trim(),
        email: document.getElementById('employeeEmail').value.trim(),
        department: document.getElementById('employeeDepartment').value.trim(),
        role: document.getElementById('employeeRole').value.trim(),
        hire_date: document.getElementById('employeeHireDate').value,
        salary: parseFloat(document.getElementById('employeeSalary').value)
    };
    
    const submitButton = e.target.querySelector('button[type="submit"]');
    const btnText = submitButton.querySelector('.btn-text');
    const btnLoader = submitButton.querySelector('.btn-loader');
    
    submitButton.disabled = true;
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline';
    
    try {
        if (currentEmployeeId) {
            // Update existing employee
            await employeeAPI.update(currentEmployeeId, formData);
        } else {
            // Create new employee
            await employeeAPI.create(formData);
        }
        
        closeEmployeeModal();
        loadEmployees();
        
    } catch (error) {
        const errorMessage = document.getElementById('formErrorMessage');
        errorMessage.textContent = error.message || 'Failed to save employee';
        errorMessage.style.display = 'block';
    } finally {
        submitButton.disabled = false;
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
}

/**
 * Edit employee (called from table)
 */
async function editEmployee(id) {
    try {
        const employee = await employeeAPI.getById(id);
        openEmployeeModal(employee);
    } catch (error) {
        showError('Failed to load employee details');
    }
}

/**
 * Delete employee (called from table)
 */
function deleteEmployee(id) {
    deleteEmployeeId = id;
    document.getElementById('deleteModal').style.display = 'flex';
}

/**
 * Close delete modal
 */
function closeDeleteModal() {
    document.getElementById('deleteModal').style.display = 'none';
    deleteEmployeeId = null;
}

/**
 * Confirm delete
 */
async function confirmDelete() {
    if (!deleteEmployeeId) return;
    
    try {
        await employeeAPI.delete(deleteEmployeeId);
        closeDeleteModal();
        loadEmployees();
    } catch (error) {
        showError('Failed to delete employee');
    }
}

/**
 * Utility: Debounce function
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Utility: Escape HTML
 */
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text ? text.replace(/[&<>"']/g, m => map[m]) : '';
}

/**
 * Utility: Format date
 */
function formatDate(dateString) {
    if (!dateString) return '';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
}

/**
 * Show error alert
 */
function showError(message) {
    alert(message);
}

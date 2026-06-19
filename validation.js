// Regex Patterns
const regexName = /^[A-Za-z\s]+$/;
const regexEmail = /^[A-Za-z0-9.]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/;
const regexNumber = /^\d{10}$/;
const regexPassword = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/;

function showError(input, message) {
    // If input is inside a pwd-wrap, attach error after the wrapper (not the input)
    const wrapper = input.closest('.pwd-wrap');
    const anchor = wrapper || input;
    let errorDiv = anchor.nextElementSibling;
    if (!errorDiv || !errorDiv.classList.contains('error-msg')) {
        errorDiv = document.createElement('div');
        errorDiv.classList.add('error-msg');
        errorDiv.style.color = '#B5432A';
        errorDiv.style.fontSize = '0.75rem';
        errorDiv.style.marginTop = '4px';
        anchor.parentNode.insertBefore(errorDiv, anchor.nextSibling);
    }
    errorDiv.textContent = message;
    errorDiv.style.display = 'block';
    input.style.borderColor = '#B5432A';
}

function clearError(input) {
    const wrapper = input.closest('.pwd-wrap');
    const anchor = wrapper || input;
    let errorDiv = anchor.nextElementSibling;
    if (errorDiv && errorDiv.classList.contains('error-msg')) {
        errorDiv.style.display = 'none';
    }
    input.style.borderColor = '';
}

function validateField(input) {
    clearError(input);
    const val = input.value.trim();
    const type = input.getAttribute('data-val');

    if (!val) {
        if (type === 'name') showError(input, 'Please enter your name.');
        else if (type === 'email') showError(input, 'Please enter your email.');
        else if (type === 'number') showError(input, 'Please enter your number.');
        else if (type === 'password') showError(input, 'Please enter your password.');
        else showError(input, 'This field is required.');
        return false;
    }

    if (type === 'name' && !regexName.test(val)) {
        showError(input, 'Name should accept only alphabetic characters.');
        return false;
    }

    if (type === 'email' && !regexEmail.test(val)) {
        showError(input, 'Please enter a valid email address.');
        return false;
    }

    if (type === 'number' && !regexNumber.test(val)) {
        showError(input, 'Phone number must be exactly 10 digits.');
        return false;
    }

    if (type === 'password' && !regexPassword.test(val)) {
        showError(input, 'Password must be min 8 chars, 1 uppercase, 1 lowercase, 1 number, 1 special char.');
        return false;
    }

    if (type === 'confirm') {
        const form = input.closest('form') || input.closest('.form-container') || input.parentElement;
        const passInput = form.querySelector('[data-val="password"]');
        if (passInput && val !== passInput.value.trim()) {
            showError(input, 'Passwords do not match.');
            return false;
        }
    }

    return true;
}

// Attach blur listeners dynamically to anything with data-val
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-val]').forEach(input => {
        input.addEventListener('blur', () => validateField(input));
        input.addEventListener('input', () => clearError(input));
    });
});

function handleValidatedSubmit(event, redirectUrl) {
    event.preventDefault();
    const container = event.target.closest('form') || event.target.closest('.form-container') || event.target.parentElement;
    
    // Find all inputs that have data-val attribute within this container
    const inputs = container.querySelectorAll('[data-val]');
    let isValid = true;

    inputs.forEach(input => {
        if (!validateField(input)) {
            isValid = false;
        }
    });

    if (isValid) {
        // Special case for login
        if (redirectUrl === 'dashboard.html') {
            const emailInput = container.querySelector('[data-val="email"]');
            if (emailInput) {
                const email = emailInput.value.trim();
                const namePart = email.split('@')[0];
                const name = namePart.charAt(0).toUpperCase() + namePart.slice(1);
                localStorage.setItem('userEmail', email);
                localStorage.setItem('userName', name);
            }
        }
        
        window.location.href = redirectUrl || '404.html';
    } else {
        alert("Please enter valid data in all fields before proceeding.");
    }
}

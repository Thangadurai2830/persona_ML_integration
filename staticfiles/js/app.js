// 🚀 PERSONA PREDICTION SYSTEM - ADVANCED JAVASCRIPT
// Modern ES6+ JavaScript for enhanced user experience

class PersonaApp {
    constructor() {
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.setupAnimations();
        this.setupFormValidation();
        this.setupLoadingStates();
        this.setupThemeToggle();
        this.initializePage();
    }

    // Initialize page with animations
    initializePage() {
        // Animate elements on page load
        this.animateOnLoad();
        
        // Setup intersection observer for scroll animations
        this.setupScrollAnimations();
        
        // Initialize tooltips
        this.initializeTooltips();
    }

    // Setup event listeners
    setupEventListeners() {
        // Form submission handling
        const forms = document.querySelectorAll('form');
        forms.forEach(form => {
            form.addEventListener('submit', this.handleFormSubmit.bind(this));
        });

        // Button click animations
        const buttons = document.querySelectorAll('.btn');
        buttons.forEach(button => {
            button.addEventListener('click', this.handleButtonClick.bind(this));
        });

        // Card hover effects
        const cards = document.querySelectorAll('.card');
        cards.forEach(card => {
            card.addEventListener('mouseenter', this.handleCardHover.bind(this));
            card.addEventListener('mouseleave', this.handleCardLeave.bind(this));
        });
    }

    // Setup scroll animations
    setupScrollAnimations() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-slide-up');
                }
            });
        }, observerOptions);

        // Observe all cards and important elements
        const elementsToObserve = document.querySelectorAll('.card, .alert, .prediction-result');
        elementsToObserve.forEach(el => observer.observe(el));
    }

    // Animate elements on page load
    animateOnLoad() {
        // Staggered animation for cards
        const cards = document.querySelectorAll('.card');
        cards.forEach((card, index) => {
            setTimeout(() => {
                card.classList.add('animate-fade-in');
            }, index * 150);
        });

        // Animate navbar
        const navbar = document.querySelector('.navbar');
        if (navbar) {
            setTimeout(() => {
                navbar.style.transform = 'translateY(0)';
                navbar.style.opacity = '1';
            }, 100);
        }
    }

    // Form validation and enhancement
    setupFormValidation() {
        const inputs = document.querySelectorAll('.form-control');
        
        inputs.forEach(input => {
            // Real-time validation
            input.addEventListener('input', (e) => {
                this.validateField(e.target);
            });

            // Focus/blur effects
            input.addEventListener('focus', (e) => {
                this.handleInputFocus(e.target);
            });

            input.addEventListener('blur', (e) => {
                this.handleInputBlur(e.target);
            });
        });
    }

    // Validate individual field
    validateField(input) {
        const value = input.value.trim();
        const type = input.type;
        let isValid = true;
        let errorMessage = '';

        // Remove existing error states
        this.clearFieldError(input);

        // Validation rules
        switch (type) {
            case 'email':
                isValid = this.isValidEmail(value);
                errorMessage = 'Please enter a valid email address';
                break;
            case 'number':
                isValid = value !== '' && !isNaN(value) && parseFloat(value) >= 0;
                errorMessage = 'Please enter a valid number';
                break;
            case 'text':
                if (input.name === 'username') {
                    isValid = value.length >= 3;
                    errorMessage = 'Username must be at least 3 characters';
                }
                break;
            case 'password':
                isValid = value.length >= 6;
                errorMessage = 'Password must be at least 6 characters';
                break;
        }

        if (input.hasAttribute('required') && value === '') {
            isValid = false;
            errorMessage = 'This field is required';
        }

        if (!isValid) {
            this.showFieldError(input, errorMessage);
        } else {
            this.showFieldSuccess(input);
        }

        return isValid;
    }

    // Email validation
    isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    // Show field error
    showFieldError(input, message) {
        input.classList.add('is-invalid');
        input.classList.remove('is-valid');
        
        // Create or update error message
        let errorDiv = input.parentNode.querySelector('.field-error');
        if (!errorDiv) {
            errorDiv = document.createElement('div');
            errorDiv.className = 'field-error';
            input.parentNode.appendChild(errorDiv);
        }
        
        errorDiv.textContent = message;
        errorDiv.style.display = 'block';
    }

    // Show field success
    showFieldSuccess(input) {
        input.classList.add('is-valid');
        input.classList.remove('is-invalid');
        this.clearFieldError(input);
    }

    // Clear field error
    clearFieldError(input) {
        input.classList.remove('is-invalid', 'is-valid');
        const errorDiv = input.parentNode.querySelector('.field-error');
        if (errorDiv) {
            errorDiv.style.display = 'none';
        }
    }

    // Handle form submission
    handleFormSubmit(e) {
        const form = e.target;
        const submitBtn = form.querySelector('button[type="submit"]');
        
        // Validate all fields
        const inputs = form.querySelectorAll('.form-control');
        let isFormValid = true;
        
        inputs.forEach(input => {
            if (!this.validateField(input)) {
                isFormValid = false;
            }
        });

        if (!isFormValid) {
            e.preventDefault();
            this.showFormError('Please correct the errors above');
            return;
        }

        // Show loading state
        if (submitBtn) {
            this.showButtonLoading(submitBtn);
        }

        // Show success message for prediction forms
        if (form.querySelector('[name="age"]')) {
            this.showPredictionLoading();
        }
    }

    // Show form error message
    showFormError(message) {
        this.showNotification(message, 'error');
    }

    // Show button loading state
    showButtonLoading(button) {
        const originalText = button.textContent;
        button.innerHTML = `
            <span class="loading-spinner"></span>
            Processing...
        `;
        button.disabled = true;
        
        // Store original text for restoration
        button.dataset.originalText = originalText;
    }

    // Show prediction loading
    showPredictionLoading() {
        const resultContainer = document.querySelector('.prediction-result');
        if (resultContainer) {
            resultContainer.innerHTML = `
                <div class="text-center">
                    <div class="loading-spinner mx-auto mb-3"></div>
                    <h5>Analyzing your data...</h5>
                    <p class="text-muted">AI is processing your persona prediction</p>
                </div>
            `;
        }
    }

    // Handle button clicks
    handleButtonClick(e) {
        const button = e.target;
        
        // Ripple effect
        this.createRippleEffect(button, e);
        
        // Haptic feedback (if supported)
        if (navigator.vibrate) {
            navigator.vibrate(50);
        }
    }

    // Create ripple effect
    createRippleEffect(button, event) {
        const rect = button.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = event.clientX - rect.left - size / 2;
        const y = event.clientY - rect.top - size / 2;
        
        const ripple = document.createElement('span');
        ripple.className = 'ripple-effect';
        ripple.style.cssText = `
            position: absolute;
            width: ${size}px;
            height: ${size}px;
            left: ${x}px;
            top: ${y}px;
            background: rgba(255, 255, 255, 0.5);
            border-radius: 50%;
            transform: scale(0);
            animation: ripple 0.6s ease-out;
            pointer-events: none;
        `;
        
        // Add ripple CSS if not exists
        if (!document.querySelector('#ripple-styles')) {
            const style = document.createElement('style');
            style.id = 'ripple-styles';
            style.textContent = `
                @keyframes ripple {
                    to {
                        transform: scale(2);
                        opacity: 0;
                    }
                }
                .btn {
                    position: relative;
                    overflow: hidden;
                }
            `;
            document.head.appendChild(style);
        }
        
        button.appendChild(ripple);
        
        setTimeout(() => {
            ripple.remove();
        }, 600);
    }

    // Handle card hover
    handleCardHover(e) {
        const card = e.target.closest('.card');
        card.style.transform = 'translateY(-10px) scale(1.02)';
    }

    // Handle card leave
    handleCardLeave(e) {
        const card = e.target.closest('.card');
        card.style.transform = 'translateY(0) scale(1)';
    }

    // Handle input focus
    handleInputFocus(input) {
        const formGroup = input.closest('.form-group');
        if (formGroup) {
            formGroup.classList.add('focused');
        }
    }

    // Handle input blur
    handleInputBlur(input) {
        const formGroup = input.closest('.form-group');
        if (formGroup) {
            formGroup.classList.remove('focused');
        }
    }

    // Setup loading states
    setupLoadingStates() {
        // Add loading styles
        const style = document.createElement('style');
        style.textContent = `
            .field-error {
                color: #e53e3e;
                font-size: 0.875rem;
                margin-top: 0.25rem;
                display: none;
                animation: slideUp 0.3s ease-out;
            }
            
            .form-control.is-invalid {
                border-color: #e53e3e;
                box-shadow: 0 0 0 3px rgba(229, 62, 62, 0.1);
            }
            
            .form-control.is-valid {
                border-color: #38a169;
                box-shadow: 0 0 0 3px rgba(56, 161, 105, 0.1);
            }
            
            .form-group.focused .form-label {
                color: #667eea;
                transform: translateY(-2px);
            }
            
            .notification {
                position: fixed;
                top: 20px;
                right: 20px;
                padding: 1rem 1.5rem;
                border-radius: 0.5rem;
                color: white;
                font-weight: 500;
                z-index: 1000;
                animation: slideInRight 0.3s ease-out;
                box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
            }
            
            .notification.success {
                background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            }
            
            .notification.error {
                background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
            }
            
            .notification.info {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            
            @keyframes slideInRight {
                from {
                    transform: translateX(100%);
                    opacity: 0;
                }
                to {
                    transform: translateX(0);
                    opacity: 1;
                }
            }
        `;
        document.head.appendChild(style);
    }

    // Setup theme toggle
    setupThemeToggle() {
        // Check for saved theme preference
        const savedTheme = localStorage.getItem('theme');
        const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        
        const theme = savedTheme || (prefersDark ? 'dark' : 'light');
        document.documentElement.setAttribute('data-theme', theme);
        
        // Listen for system theme changes
        window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
            if (!localStorage.getItem('theme')) {
                document.documentElement.setAttribute('data-theme', e.matches ? 'dark' : 'light');
            }
        });
    }

    // Initialize tooltips
    initializeTooltips() {
        // Add tooltip functionality for elements with title attribute
        const tooltipElements = document.querySelectorAll('[title]');
        
        tooltipElements.forEach(element => {
            const title = element.getAttribute('title');
            element.removeAttribute('title');
            
            element.addEventListener('mouseenter', (e) => {
                this.showTooltip(e.target, title);
            });
            
            element.addEventListener('mouseleave', () => {
                this.hideTooltip();
            });
        });
    }

    // Show tooltip
    showTooltip(element, text) {
        const tooltip = document.createElement('div');
        tooltip.className = 'custom-tooltip';
        tooltip.textContent = text;
        
        tooltip.style.cssText = `
            position: absolute;
            background: rgba(0, 0, 0, 0.9);
            color: white;
            padding: 0.5rem 0.75rem;
            border-radius: 0.25rem;
            font-size: 0.875rem;
            z-index: 1000;
            pointer-events: none;
            white-space: nowrap;
            backdrop-filter: blur(10px);
        `;
        
        document.body.appendChild(tooltip);
        
        const rect = element.getBoundingClientRect();
        tooltip.style.left = rect.left + (rect.width / 2) - (tooltip.offsetWidth / 2) + 'px';
        tooltip.style.top = rect.top - tooltip.offsetHeight - 8 + 'px';
        
        // Fade in
        tooltip.style.opacity = '0';
        tooltip.style.transform = 'translateY(5px)';
        tooltip.style.transition = 'all 0.2s ease-out';
        
        setTimeout(() => {
            tooltip.style.opacity = '1';
            tooltip.style.transform = 'translateY(0)';
        }, 10);
    }

    // Hide tooltip
    hideTooltip() {
        const tooltip = document.querySelector('.custom-tooltip');
        if (tooltip) {
            tooltip.style.opacity = '0';
            tooltip.style.transform = 'translateY(5px)';
            setTimeout(() => tooltip.remove(), 200);
        }
    }

    // Show notification
    showNotification(message, type = 'info', duration = 5000) {
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.textContent = message;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideInRight 0.3s ease-out reverse';
            setTimeout(() => notification.remove(), 300);
        }, duration);
    }

    // Utility: Smooth scroll to element
    scrollToElement(selector) {
        const element = document.querySelector(selector);
        if (element) {
            element.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    }

    // Utility: Format numbers
    formatNumber(num) {
        return new Intl.NumberFormat().format(num);
    }

    // Utility: Debounce function
    debounce(func, wait) {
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
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new PersonaApp();
});

// Service Worker registration for PWA functionality
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/static/js/sw.js')
            .then(registration => {
                console.log('SW registered: ', registration);
            })
            .catch(registrationError => {
                console.log('SW registration failed: ', registrationError);
            });
    });
}

// Export for module usage
if (typeof module !== 'undefined' && module.exports) {
    module.exports = PersonaApp;
}

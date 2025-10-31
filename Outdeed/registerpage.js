const passwordInput = document.getElementById('password');
const confirmPasswordInput = document.getElementById('confirmPassword');
const strengthIndicator = document.getElementById('passwordStrength');
const matchIndicator = document.getElementById('passwordMatch');

function togglePassword(fieldId) {
  const field = document.getElementById(fieldId);
  const eye = document.getElementById(fieldId + '-eye');
  
  if (field.type === 'password') {
    field.type = 'text';
    eye.classList.remove('fa-eye');
    eye.classList.add('fa-eye-slash');
  } else {
    field.type = 'password';
    eye.classList.remove('fa-eye-slash');
    eye.classList.add('fa-eye');
  }
}

function checkPasswordStrength(password) {
  let strength = 0;
  const bars = [
    document.getElementById('strength-bar-1'),
    document.getElementById('strength-bar-2'),
    document.getElementById('strength-bar-3'),
    document.getElementById('strength-bar-4')
  ];
  const strengthText = document.getElementById('strengthText');

  bars.forEach(bar => {
    bar.style.backgroundColor = '#e5e7eb';
  });

  if (password.length === 0) {
    strengthIndicator.classList.add('hidden');
    return;
  }

  strengthIndicator.classList.remove('hidden');

  if (password.length >= 8) strength++;
  if (password.match(/[a-z]/) && password.match(/[A-Z]/)) strength++;
  if (password.match(/[0-9]/)) strength++;
  if (password.match(/[^a-zA-Z0-9]/)) strength++;

  const colors = ['#ef4444', '#f59e0b', '#eab308', '#22c55e'];
  const texts = ['Weak', 'Medium', 'Good', 'Strong'];

  for (let i = 0; i < strength; i++) {
    bars[i].style.backgroundColor = colors[strength - 1];
  }

  strengthText.textContent = `Strength: ${texts[strength - 1]}`;
  strengthText.style.color = colors[strength - 1];
}

function checkPasswordMatch() {
  const password = passwordInput.value;
  const confirmPassword = confirmPasswordInput.value;

  if (confirmPassword.length === 0) {
    matchIndicator.classList.add('hidden');
    return;
  }

  matchIndicator.classList.remove('hidden');

  if (password === confirmPassword) {
    matchIndicator.textContent = '✓ Passwords match';
    matchIndicator.className = 'text-xs text-green-600';
  } else {
    matchIndicator.textContent = '✗ Passwords do not match';
    matchIndicator.className = 'text-xs text-red-600';
  }
}

// Function to display success popup
function showSuccessPopup() {
  const popup = document.createElement('div');
  popup.innerHTML = `
    <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 animate-fadeIn">
      <div class="bg-white rounded-2xl p-8 max-w-md mx-4 shadow-2xl transform animate-scaleIn">
        <div class="text-center">
          <div class="mx-auto flex items-center justify-center h-16 w-16 rounded-full bg-green-100 mb-4">
            <i class="fas fa-check text-green-600 text-3xl"></i>
          </div>
          <h3 class="text-2xl font-bold text-gray-900 mb-2">Account created successfully!</h3>
          <p class="text-gray-600 mb-6">You will be redirected to the login page...</p>
          <div class="flex gap-3">
            <button onclick="this.closest('.fixed').remove(); window.location.href='login.html'" 
              class="flex-1 bg-[#E67E50] text-white px-6 py-3 rounded-lg font-semibold hover:bg-[#d66d42] transition">
              Sign In
            </button>
          </div>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(popup);
  
  setTimeout(() => {
    window.location.href = 'login.html';
  }, 2000);
}

function showErrorPopup(message) {
  const popup = document.createElement('div');
  popup.innerHTML = `
    <div class="fixed inset-0 bg-black/90 bg-opacity-50 flex items-center justify-center z-50 animate-fadeIn">
      <div class="bg-white rounded-2xl p-8 max-w-md mx-4 shadow-2xl transform animate-scaleIn">
        <div class="text-center">
          <div class="mx-auto flex items-center justify-center h-16 w-16 rounded-full bg-red-100 mb-4">
            <i class="fas fa-exclamation-triangle text-red-600 text-3xl"></i>
          </div>
          <h3 class="text-2xl font-bold text-gray-900 mb-2">Error</h3>
          <p class="text-gray-600 mb-6">${message}</p>
          <button onclick="this.closest('.fixed').remove()" 
            class="w-full bg-red-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-red-700 transition">
            Close
          </button>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(popup);
}

passwordInput.addEventListener('input', (e) => {
  checkPasswordStrength(e.target.value);
  checkPasswordMatch();
});

confirmPasswordInput.addEventListener('input', checkPasswordMatch);

document.getElementById('signupForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  
  if (passwordInput.value !== confirmPasswordInput.value) {
    showErrorPopup('Passwords do not match!');
    return;
  }
  
  if (passwordInput.value.length < 8) {
    showErrorPopup('Password must be at least 8 characters long!');
    return;
  }

  const formData = {
    firstname: document.getElementById('firstname').value,
    lastname: document.getElementById('lastname').value,
    email: document.getElementById('email').value,
    username: document.getElementById('username').value,
    phone: document.getElementById('phone').value,
    password: passwordInput.value
  };

  const submitButton = e.target.querySelector('button[type="submit"]');
  const originalText = submitButton.textContent;
  submitButton.disabled = true;
  submitButton.textContent = 'Creating...';

  try {
    const response = await fetch('http://localhost:5000/users', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(formData)
    });

    const data = await response.json();

    if (response.ok) {
        if(data[1] === 201){
            showSuccessPopup();
        }
        else{
            showErrorPopup(data[0].message)
        }
    } else {
      showErrorPopup(data.message || 'An error occurred while creating the account.');
    }
  } catch (error) {
    console.error('Error:', error);
    showErrorPopup('Server connection error. Please try again.');
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = originalText;
  }
});
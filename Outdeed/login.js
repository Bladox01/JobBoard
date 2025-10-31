function togglePassword() {
  const field = document.getElementById('password');
  const eye = document.getElementById('password-eye');
  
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

function showSuccessPopup() {
  const popup = document.createElement('div');
  popup.innerHTML = `
    <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 animate-fadeIn">
      <div class="bg-white rounded-2xl p-8 max-w-md mx-4 shadow-2xl transform animate-scaleIn">
        <div class="text-center">
          <div class="mx-auto flex items-center justify-center h-16 w-16 rounded-full bg-green-100 mb-4">
            <i class="fas fa-check text-green-600 text-3xl"></i>
          </div>
          <h3 class="text-2xl font-bold text-gray-900 mb-2">Login successful!</h3>
          <p class="text-gray-600 mb-6">You will be redirected...</p>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(popup);
  
  setTimeout(() => {
    window.location.href = 'profil.html';
  }, 1500);
}

function showErrorPopup(message) {
  const popup = document.createElement('div');
  popup.innerHTML = `
    <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 animate-fadeIn">
      <div class="bg-white rounded-2xl p-8 max-w-md mx-4 shadow-2xl transform animate-scaleIn">
        <div class="text-center">
          <div class="mx-auto flex items-center justify-center h-16 w-16 rounded-full bg-red-100 mb-4">
            <i class="fas fa-times text-red-600 text-3xl"></i>
          </div>
          <h3 class="text-2xl font-bold text-gray-900 mb-2">Login Failed</h3>
          <p class="text-gray-600 mb-6">${message}</p>
          <button onclick="this.closest('.fixed').remove()" 
            class="w-full bg-red-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-red-700 transition">
            Try Again
          </button>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(popup);
}

document.getElementById('loginForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  
  const loginData = {
    username: document.getElementById('username').value,
    password: document.getElementById('password').value
  };

  const submitButton = e.target.querySelector('button[type="submit"]');
  const originalText = submitButton.textContent;
  submitButton.disabled = true;
  submitButton.textContent = 'Signing in...';

  try {
    const response = await fetch('http://localhost:5000/users/login', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(loginData)
    });

    const data = await response.json();

    if (response.ok) {
      if (data.token) {
        localStorage.setItem('jwt_token', data.token);
        localStorage.setItem('user', JSON.stringify(data.user || {}));
        showSuccessPopup();
      } else {
        showErrorPopup('Invalid response from server.');
      }
    } else {
      if (response.status === 401) {
        showErrorPopup('Invalid username or password.');
      } else {
        showErrorPopup(data.message || 'An error occurred. Please try again.');
      }
    }
  } catch (error) {
    console.error('Error:', error);
    showErrorPopup('Server connection error. Please try again later.');
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = originalText;
  }
});
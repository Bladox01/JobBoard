const firstNameInput = document.getElementById('firstname');
const lastNameInput = document.getElementById('lastname');
const usernameInput = document.getElementById('username');
const emailInput = document.getElementById('emailaddress');
const postaladdressInput = document.getElementById('postaladdress'); 
const phoneInput = document.getElementById('phone');
const cvFileInput = document.getElementById('cvFile');
const form = document.getElementById('signupForm');

function showSuccessPopup() {
  const popup = document.createElement('div');
  popup.innerHTML = `
    <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 animate-fadeIn">
      <div class="bg-white rounded-2xl p-8 max-w-md mx-4 shadow-2xl transform animate-scaleIn text-center">
        <h3 class="text-2xl font-bold text-gray-900 mb-4">Profil sauvegardé avec succès !</h3>
        <button onclick="this.closest('.fixed').remove()" 
          class="bg-[#E67E50] text-white px-6 py-3 rounded-lg font-semibold hover:bg-[#d66d42] transition">
          Fermer
        </button>
      </div>
    </div>
  `;
  document.body.appendChild(popup);
}

function showErrorPopup(message) {
  const popup = document.createElement('div');
  popup.innerHTML = `
    <div class="fixed inset-0 bg-black/50 flex items-center justify-center z-50 animate-fadeIn">
      <div class="bg-white rounded-2xl p-8 max-w-md mx-4 shadow-2xl transform animate-scaleIn text-center">
        <h3 class="text-2xl font-bold text-red-600 mb-4">Erreur</h3>
        <p class="text-gray-600 mb-6">${message}</p>
        <button onclick="this.closest('.fixed').remove()" 
          class="w-full bg-red-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-red-700 transition">
          Fermer
        </button>
      </div>
    </div>
  `;
  document.body.appendChild(popup);
}

form.addEventListener('submit', (e) => {
  e.preventDefault();

  const formData = {
    firstname: firstNameInput.value,
    lastname: lastNameInput.value,
    username: usernameInput.value,
    email: emailInput.value,
    postaladdress: postaladdressInput.value,
    phone: phoneInput.value,
    cvFileName: cvFileInput.files[0]?.name || ''
  };

  fetch('http://localhost:5000/users', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(formData)
  })
  .then(res => res.json())
  .then(data => {
    showSuccessPopup();
    console.log('Réponse serveur:', data);
  })
  .catch(err => {
    console.error('Erreur serveur:', err);
    showErrorPopup('Impossible de sauvegarder le profil. Veuillez réessayer.');
  });
});

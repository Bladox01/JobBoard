    // Store pour les descriptions déjà chargées et les états
    const jobDescriptions = {};
    const expandedStates = {};
    let currentJobData = {};
    
    function fetchJobs(job) {
      return fetch('http://localhost:5000/advertisements/title/' + job)
        .then(response => response.text())
        .catch(error => {
          console.log(error);
          throw error;
        });
    }


async function autoFillUserInfo() {
  const token = localStorage.getItem('jwt_token'); // ou sessionStorage selon ton app
  if (!token) return;

  try {
    const response = await fetch('http://localhost:5000/users/me', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });

    if (!response.ok) {
      console.warn('Impossible de récupérer les infos utilisateur:', response.status);
      return;
    }

    const data = await response.json();
    if (!data.success || !data.data) return;

    const user = data.data;

    // Sélection des inputs du formulaire
    const firstNameInput = document.getElementById('firstName');
    const lastNameInput = document.getElementById('lastName');
    const emailInput = document.getElementById('email');
    const phoneInput = document.getElementById('phone');

    // Préremplissage
    if (firstNameInput && user.firstname) firstNameInput.value = user.firstname;
    if (lastNameInput && user.lastname) lastNameInput.value = user.lastname;
    if (emailInput && user.email) emailInput.value = user.email;
    if (phoneInput && user.phone) phoneInput.value = user.phone;

  } catch (error) {
    console.error('Erreur lors du préremplissage utilisateur:', error);
  }
}


    
    
    let params = new URLSearchParams(document.location.search);
    let job = params.get('job');
    if(job == null) {
      job = "";
    }
    document.getElementById('searchInput').value = job;
    
    fetchJobs(job).then(html => {
      let jobList = document.getElementById('sectionJobs');
      jobList.innerHTML = html;
    }).catch(error => {
      console.error('Failed to fetch jobs:', error);
      document.getElementById('sectionJobs').innerHTML = '<p>Erreur lors du chargement</p>';
    });
    
    function search() {
      let job = document.getElementById('searchInput')
      window.location.href = `advertisements.html?job=${job.value}`;
    }
    
    async function readmore(id) {
      const descContainer = document.querySelector(`.job-description-${id}`);
      const button = document.querySelector(`#read-btn-${id}`);
      
      if (!descContainer || !button) {
        console.error(`Elements not found for job ${id}`);
        return;
      }
      
      // Si la description est déjà visible, la masquer
      if (expandedStates[id]) {
        hideDescription(id, descContainer, button);
        return;
      }
      
      // Si la description n'est pas encore chargée, la récupérer via AJAX
      if (!jobDescriptions[id]) {
        // Afficher le loader dans le bouton
        const originalButtonText = button.innerHTML;
        button.innerHTML = '<span class="loader"></span>Loading...';
        button.disabled = true;
        
        try {
          const response = await fetch('http://localhost:5000/advertisements/' + id);
          
          if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
          }
          
          const data = await response.json();
          
          if (data.success && data.data && data.data.description) {
            jobDescriptions[id] = data.data.description;
            // Stocker les données du job pour le formulaire
            currentJobData[id] = data.data;
            // Afficher la description avec animation
            showDescription(id, descContainer, button);
          } else {
            descContainer.innerHTML = '<div class="description-text">Description non disponible</div>';
            descContainer.classList.add('show', 'slide-down');
            button.innerHTML = '<i class="fas fa-chevron-up"></i> Read less';
            expandedStates[id] = true;
          }
        } catch (error) {
          console.error('Error fetching job description:', error);
          descContainer.innerHTML = '<div class="description-text" style="border-left-color: #ef4444;">Erreur lors du chargement de la description</div>';
          descContainer.classList.add('show', 'slide-down');
          button.innerHTML = originalButtonText;
        } finally {
          button.disabled = false;
        }
      } else {
        // Si la description est déjà en cache, l'afficher directement
        showDescription(id, descContainer, button);
      }
    }
    
    function showDescription(id, descContainer, button) {
      // Ajouter le contenu avec style
      descContainer.innerHTML = `<div class="description-text">${jobDescriptions[id]}</div>`;
      
      // Ajouter les classes pour l'animation
      descContainer.classList.add('show', 'slide-down');
      
      // Mettre à jour le bouton
      button.innerHTML = '<i class="fas fa-chevron-up"></i> Read less';
      button.style.backgroundColor = '#3B82F6';
      
      // Mettre à jour l'état
      expandedStates[id] = true;
    }
    
    function hideDescription(id, descContainer, button) {
      // Retirer la classe show pour masquer avec animation
      descContainer.classList.remove('show');
      
      // Après l'animation, retirer le contenu
      setTimeout(() => {
        descContainer.classList.remove('slide-down');
        descContainer.innerHTML = '';
      }, 500);
      
      // Mettre à jour le bouton
      button.innerHTML = '<i class="fas fa-chevron-down"></i> Read more';
      button.style.backgroundColor = '#60A5FA';
      
      // Mettre à jour l'état
      expandedStates[id] = false;
    }
    
    // Functions for Application Modal
function openApplicationModal(jobId, jobTitle, companyName) {
  const modal = document.getElementById('applicationModal');
  const modalJobTitle = document.getElementById('modalJobTitle');
  const jobIdInput = document.getElementById('jobIdInput');

  // Remplir le titre et l’ID du job
  modalJobTitle.textContent = `${jobTitle} at ${companyName}`;
  jobIdInput.value = jobId;

  // Réinitialiser le formulaire et le message de succès
  document.getElementById('applicationForm').reset();
  document.getElementById('successMessage').classList.remove('show');

  // Afficher le modal
  modal.classList.add('show');
  document.body.style.overflow = 'hidden';

  // 🔥 Préremplir automatiquement si JWT présent
  autoFillUserInfo();
}

    
    function closeApplicationModal() {
      const modal = document.getElementById('applicationModal');
      modal.classList.remove('show');
      document.body.style.overflow = 'auto';
    }
    

async function submitApplication(event) {
  event.preventDefault();

  const submitBtn = document.getElementById('submitBtn');
  const originalBtnText = submitBtn.innerHTML;
  submitBtn.disabled = true;
  submitBtn.innerHTML = '<span class="loader"></span>Sending...';

  const jobId = document.getElementById('jobIdInput').value;
  const data = {
    firstname: document.getElementById('firstName').value,
    lastname: document.getElementById('lastName').value,
    email: document.getElementById('email').value,
    phone: document.getElementById('phone').value,
    motivation_letter: document.getElementById('coverLetter').value,
    advertisement_id: jobId
  };

  const token = localStorage.getItem('jwt_token');

  try {
    console.log('Sending POST payload:', data); // 🔥 Debug

    const response = await fetch('http://localhost:5000/applications/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(data)
    });

    console.log('HTTP status:', response.status);

    const json = await response.json();
    console.log('Response JSON:', json);

    if (!response.ok || !json.success) {
      throw new Error(json.message || 'Failed to submit application');
    }

    document.getElementById('successMessage').classList.add('show');

    setTimeout(() => closeApplicationModal(), 3000);

  } catch (error) {
    console.error('Error submitting application:', error);
    alert('An error occurred while submitting your application. Please try again.');
  } finally {
    submitBtn.disabled = false;
    submitBtn.innerHTML = originalBtnText;
  }
}
    
    // Close modal when clicking outside
    window.onclick = function(event) {
      const modal = document.getElementById('applicationModal');
      if (event.target === modal) {
        closeApplicationModal();
      }
    }
    
    // Handle ESC key to close modal
    document.addEventListener('keydown', function(event) {
      if (event.key === 'Escape') {
        closeApplicationModal();
      }
    });
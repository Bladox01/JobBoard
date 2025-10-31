let sectionCompanies = document.getElementById("sectionCompanies");
let sectionJobs = document.getElementById("sectionJobs");
let sectionUsers = document.getElementById("sectionUsers");

async function deleteCompany(id) {
    await fetch(`http://localhost:5000/companies/${id}`, {
        method: "DELETE", headers: {
            'Content-Type': 'application/json',
           //!\\ 'Authorization': "admin" //!\\
        },
    })
    window.location.reload();
}
async function deleteJob(id) {
    await fetch(`http://localhost:5000/advertisements/${id}`, {
        method: "DELETE", headers: {
            'Content-Type': 'application/json',
           //!\\ 'Authorization': "admin" //!\\
        },
    })
    window.location.reload();
}
// async function deleteUser(id) {
//     await fetch(`http://localhost:5000/companies/${id}`, {
//         method: "DELETE", headers: {
//             'Content-Type': 'application/json',
//            //!\\ 'Authorization': "admin" //!\\
//         },
//     })
//     window.location.reload();
// }
async function admin() {
    const responseCompanies = await fetch("http://localhost:5000/companies/", {
        method: "GET", headers: {
            'Content-Type': 'application/json',
            //!\\ 'Authorization': "admin" //!\\
        },
    })
    const resultCompanies = await responseCompanies.json();

    sectionCompanies.innerHTML = resultCompanies.data.map(companies => `
        <div class="flex">
            <input class="cursor-pointer mr-4 text-red-500 font-bold" onclick="deleteCompany(${companies.id})" type="button" value="x"/>
            <img src="img/${companies.logo}"  class="mr-4"/>
            <p>${companies.name}</p>
        </div>
    `).join("")


    const responseJobs = await fetch("http://localhost:5000/advertisements/", {
        method: "GET", headers: {
            'Content-Type': 'application/json',
            //!\\ 'Authorization': "admin" //!\\
        },
    })
    const resultJobs = await responseJobs.json();

    sectionJobs.innerHTML = resultJobs.data.map(job => `
        <div class="flex">
            <input class="cursor-pointer mr-4 text-red-500 font-bold" onclick="deleteJob(${job.id})" type="button" value="x"/>
            <p>${job.title} (${job.salary}) ${job.job_type} : ${job.location}</p>
        </div>
    `).join("")


    const responseUser = await fetch("http://localhost:5000/users/", {
        method: "GET", headers: {
            'Content-Type': 'application/json'
        },
    })
    const resultUsers = await responseUsers.json();

    sectionUsers.innerHTML = resultUsers.data.map(user => `
        <div class="flex">
            <input class="cursor-pointer mr-4 text-red-500 font-bold" onclick="deleteUser(${user.id})" type="button" value="x"/>
            <p>${user.full_name}  alias ${user.username} : </p>
            <ul>
                <li>email : ${user.email}</li>
                <li>phone : ${user.phone}</li>
            </ul>
        </div>
    `).join("")


}
admin()
const jwt_token = window.localStorage.getItem("jwt_token");  
const user = JSON.parse(window.localStorage.getItem("user"));  
  
let connected = false  
  
async function testToken() {  
    const response = await fetch(`http://localhost:5000/users/${user.id}`, {  
        method: "GET", headers: {  
            'Content-Type': 'application/json',  
            'Authorization': `Bearer ${jwt_token}`  
        },  
    })  
  
    if (response.status != 200) {  
        logOut()  
        return false  
    } else {  
        return true  
    }  
}  
  
function logOut() {  
    window.localStorage.removeItem("jwt_token")  
    window.localStorage.removeItem("user")  
    window.location.pathname = "Outdeed/index.html"  
}  
  
function renderPage(connected) {  
    let headerJs = document.getElementById("headerJs");  
    let register = `  
        <a href="register.html" id="signUpButton" class="px-5 py-2 border-2 border-[#E67E50] bg-[#E67E50] text-white text-sm hover:opacity-80 transition rounded-lg cursor-pointer">  
          Sign up  
        </a>`  
    let login = `  
        <a href="login.html" id="signInButton" class="px-5 py-2 border-2 border-black/45 bg-white text-gray-600 text-sm hover:opacity-80 transition rounded-lg cursor-pointer">  
          Sign in  
        </a>`  
    let titlePage = document.title  
    titlePage = titlePage.split(" ")  
  
    let inputHeader = ""  
    if (titlePage[2] === "Create" && user === null) {  
        inputHeader = login  
    }  
    else if (titlePage[2] === "Sign" && user === null) {  
        inputHeader = register  
    }  
    else if (user === null) {  
        inputHeader = login + register  
    }  
  
    if (connected === true) {  
        headerJs.innerHTML = `  
        <div class="flex items-center gap-5">  
            <div class="text-2xl font-bold text-black cursor-pointer" id="divHome" >OUTDEED</div>  
            <div class="text-sm text-gray-600">Le travail fermé pour tous</div>  
            </div>  
            <div class="flex gap-3">  
            <a href="#" id="logout"class="px-5 py-2 border-2 border-[#E67E50] bg-[#E67E50] text-white text-sm hover:opacity-80 transition rounded-lg cursor-pointer">  
            Logout  
            </a>  
        </div>  
        `  
  
        let logout = document.getElementById("logout");  
        logout.addEventListener("click", () => {  
            logOut()  
        })  

    } else if (connected === false) {  
        headerJs.innerHTML = `  
        <div class="flex items-center gap-5">  
            <div class="text-2xl font-bold text-black cursor-pointer" id="divHome" >OUTDEED</div>  
            <div class="text-sm text-gray-600">Le travail fermé pour tous</div>  
        </div>  
        <div class="flex gap-3">  
            ${inputHeader}  
        </div>  
        `  
  
    }

    let divHome = document.getElementById("divHome");  
    divHome.addEventListener("click", () => {
        window.location.pathname = "Outdeed/index.html"
    })  

    //nav//
  
    let navJs = document.getElementById("navJs");  
    let jobPageSelected = "";  
    let companyPageSelected = "";  
    let profilPageSelected = "";  
    let hover = "hover:";  
  
    if (titlePage[2] === "Jobs") {  
        jobPageSelected = "";  
        profilPageSelected = hover;  
        companyPageSelected = hover;  
    } else if (titlePage[3] === "Profil") {  
        jobPageSelected = hover;  
        profilPageSelected = "";  
        companyPageSelected = hover;  
    } else if (titlePage[2] === "Company") {  
        jobPageSelected = hover;  
        profilPageSelected = hover;  
        companyPageSelected = "";  
    } else {  
        jobPageSelected = hover;  
        companyPageSelected = hover;  
        profilPageSelected = hover;  
    }  
      
    if (connected === false) {  
        navJs.innerHTML = `  
        <div class="max-w-screen-xl mx-auto h-full flex flex-row justify-center items-center gap-12 px-4">  
            <a href="jobs.html" class="block h-16 text-2xl text-black font-semibold ${jobPageSelected}bg-[#E67E50] ${jobPageSelected}text-white transition flex items-center px-4">  
            Jobs  
            </a>  
            <a href="company.html" class="block h-16 text-2xl text-black font-semibold ${companyPageSelected}bg-[#E67E50] ${companyPageSelected}text-white transition flex items-center px-4">  
            Company  
            </a>  
        </div>  
        `  
    } else {  
        navJs.innerHTML = `  
            <div class="max-w-screen-xl mx-auto h-full flex flex-row justify-center items-center gap-12 px-4">  
                <a href="jobs.html" class="block h-16 text-2xl text-black font-semibold ${jobPageSelected}bg-[#E67E50] ${jobPageSelected}text-white transition flex items-center px-4">  
                Jobs  
                </a>  
                <a href="company.html" class="block h-16 text-2xl text-black font-semibold ${companyPageSelected}bg-[#E67E50] ${companyPageSelected}text-white transition flex items-center px-4">  
                Company  
                </a>  
                <a href="profil.html" class="block h-16 text-2xl text-black font-semibold ${profilPageSelected}bg-[#E67E50] ${profilPageSelected}text-white transition flex items-center px-4">  
                Profil  
                </a>  
            </div>  
        `  
    }  
  
    let footerJs = document.getElementById("footerJs");  
    footerJs.innerHTML = `  
           <div class="flex flex-col md:flex-row justify-between items-center gap-3 md:gap-6">  
            <div class="flex gap-4 md:gap-6 text-xs md:text-sm">  
                <a href="#about" class="hover:text-[#E67E50] transition">About Us</a>  
                <a href="#privacy" class="hover:text-[#E67E50] transition">Privacy</a>  
                <a href="#contact" class="hover:text-[#E67E50] transition">Contact</a>  
            </div>  
              
            <div class="flex items-center gap-3 md:gap-4">  
                <div class="w-7 h-7 md:w-8 md:h-8 bg-white rounded-full flex items-center justify-center text-[#2c2c2c] font-bold cursor-pointer hover:bg-[#E67E50] hover:text-white transition">  
                    <i class="fab fa-linkedin-in text-xs md:text-sm"></i>  
                </div>  
                <div class="hidden sm:flex items-center gap-2">  
                    <input   
                        type="email"   
                        placeholder="Enter email"   
                        class="px-3 py-1.5 rounded text-xs text-gray-800 border-none outline-none w-32 md:w-40">  
                    <a class="px-3 md:px-4 py-1.5 bg-[#4A7CFF] text-white rounded text-xs font-semibold hover:bg-[#3A6CDF] transition">  
                        Subscribe  
                    </a>  
                </div>  
            </div>  
        </div>  
          
        <div class="text-center mt-2 pt-2 md:mt-3 md:pt-3 border-t border-gray-700 text-xs text-gray-400">  
            © 2025 outdeed.com. All Rights Reserved  
        </div>  
    `  
}  
  
async function init() {  
    if (user === null) {  
        connected = false  
    } else {  
        connected = await testToken()  
    }  
      
    renderPage(connected)  
}  
  
init()  
function tokenCheck(){
    const token = localStorage.getItem("token") || sessionStorage.getItem("token");
    if (!token) {
        window.location.href = "./../login/index.html";
    }
}

tokenCheck()
document.getElementById('logoutForm').addEventListener('submit', async function (e) {
    e.preventDefault();
    localStorage.removeItem("token");
    tokenCheck();
});
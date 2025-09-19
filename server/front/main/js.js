const token = localStorage.getItem("token");
if (!token) {
    window.location.href = "./../register/index.html";
}
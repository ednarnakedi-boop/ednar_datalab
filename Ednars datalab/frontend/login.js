function showCreate() {
    document.getElementById('loginBox').classList.add('hidden');
    document.getElementById('createBox').classList.remove('hidden');
}
function showLogin() {
    document.getElementById('createBox').classList.add('hidden');
    document.getElementById('loginBox').classList.remove('hidden');
}

async function createAccount() {
    let data = {
        name: document.getElementById('regName').value,
        email: document.getElementById('regEmail').value,
        password: document.getElementById('regPassword').value,
        q1: document.getElementById('q1').value,
        a1: document.getElementById('a1').value,
        q2: document.getElementById('q2').value,
        a2: document.getElementById('a2').value,
        q3: document.getElementById('q3').value,
        a3: document.getElementById('a3').value
    };
    if (!data.name || !data.email || !data.password || !data.a1 || !data.a2 || !data.a3) {
        document.getElementById('message2').innerHTML = " Fill ALL fields and answer all 3 security questions.";
        document.getElementById('message2').style.color = "red";
        return;
    }
    let res = await fetch('http://127.0.0.1:5000/register', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    let result = await res.json();
    alert(result.message);
    if (result.success) showLogin();
}

async function login() {
    let data = {
        email: document.getElementById('loginEmail').value,
        password: document.getElementById('loginPassword').value
    };
    let res = await fetch('http://127.0.0.1:5000/login', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    let result = await res.json();
    if (result.success) {
        alert("Welcome " + result.name);
        window.location.href = "dashboard.html";
    } else {
        document.getElementById('message').innerHTML = " " + result.message;
        document.getElementById('message').style.color = "green";
    }
}
function forgotPassword() { alert("Answer your security questions to reset password."); }
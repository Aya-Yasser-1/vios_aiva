let selected = "my";
let isUpdating = false;

// Toggle
function selectOption(type) {
    selected = type;

    const myBtn = document.getElementById("myBtn");
    const anotherBtn = document.getElementById("anotherBtn");
    const box = document.getElementById("phoneBox");

    if (type === "my") {
        myBtn.classList.add("active");
        anotherBtn.classList.remove("active");
        box.style.display = "none";
    } else {
        anotherBtn.classList.add("active");
        myBtn.classList.remove("active");
        box.style.display = "block";
    }
}

// Inputs sync
const amount = document.getElementById("amount");
const balance = document.getElementById("balanceInput");

amount.addEventListener("input", () => {
    if (isUpdating) return;
    isUpdating = true;

    const val = parseFloat(amount.value);
    if (!isNaN(val)) {
        balance.value = (val / 1.1).toFixed(2);
    } else {
        balance.value = "";
    }

    isUpdating = false;
});

balance.addEventListener("input", () => {
    if (isUpdating) return;
    isUpdating = true;

    const val = parseFloat(balance.value);
    if (!isNaN(val)) {
        amount.value = (val * 1.1).toFixed(2);
    } else {
        amount.value = "";
    }

    isUpdating = false;
});

// Recharge
function recharge() {
    const amountVal = amount.value;
    const phone = document.getElementById("phoneInput").value;

    if (!amountVal) {
        alert("Enter amount");
        return;
    }

    if (selected === "another" && !phone) {
        alert("Enter phone number");
        return;
    }

    fetch("/recharge", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            amount: amountVal,
            phone: selected === "my" ? "My Number" : phone
        })
    })
    .then(res => res.json())
    .then(data => alert(data.message));
}
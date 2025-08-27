const lightMode = document.querySelector(".light-mode");
const darkMode = document.querySelector(".dark-mode");
const rootElement = document.documentElement;

document.addEventListener("DOMContentLoaded", () => {
  const spinner = document.querySelector(".spinner");
  spinner.classList.add("hidden");
});

function toggleState(theme) {
  const rootElement = document.documentElement;
  if (theme === "day") {
    rootElement.classList.remove("day", "night");
    rootElement.classList.add("day");
  } else {
    rootElement.classList.remove("day", "night");
    rootElement.classList.add("night");
  }
}

function toggleSidebare() {
  const sidebar = document.querySelector(".sidebar");
  sidebar.classList.toggle("close");
}

function activePage(page) {
  if (page === "logout") {
    localStorage.setItem("active", "dashboard");
  } else {
    const active = document.querySelector(".active");
    active.classList.remove("active");
    localStorage.setItem("active", page);
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const items = document.querySelectorAll(".side-item");
  const activeItem = localStorage.getItem("active") || "dashboard";
  items.forEach((item) => {
    item.classList.remove(".active");
    if (item.classList.contains(activeItem)) {
      item.classList.add("active");
    }
  });
});

// SCROLLING FORM CONTROLS

const container = document.getElementsByClassName("form");
const cards = document.querySelectorAll(".form-box");
const nextButtons = document.querySelectorAll(".next-btn");
const preveBtns = document.querySelectorAll(".previous-btn");

nextButtons.forEach((button, index) => {
  button.addEventListener("click", () => {
    const nextCard = cards[index + 1];
    if (nextCard) {
      nextCard.scrollIntoView({ behavior: "smooth", inline: "center" });
    }
  });
});

preveBtns.forEach((button, index) => {
  button.addEventListener("click", () => {
    const preveCard = cards[index];
    if (preveCard) {
      preveCard.scrollIntoView({ behavior: "smooth", inline: "center" });
    }
  });
});

function table_filter(table, filter) {
  let counter = 0;
  const tableCount = document.querySelector(".table-count");
  if (tableCount) {
    tableCount.textContent = counter;
  }

  const rows = document.querySelectorAll(`.${table} tbody tr`);
  const inputValue = document.querySelector(`.${filter}`).value.toLowerCase();
  rows.forEach((row) => {
    const tds = row.querySelectorAll("td");
    const isMatch = Array.from(tds).some((td) =>
      td.textContent.toLowerCase().includes(inputValue)
    );
    row.style.display = isMatch ? "" : "none";
    if (isMatch) {
      counter += 1;
    }
    tableCount.textContent = counter;
  });
}

document.addEventListener("DOMContentLoaded", () => {
  const savedColor = localStorage.getItem("--action-color");

  if (savedColor) {
    document.documentElement.style.setProperty("--action-color", savedColor);
  }
});

function changeActionColor(action) {
  if (action == "reset") {
    const actionColor = "#5a4dff";
    document.documentElement.style.setProperty("--action-color", actionColor);

    localStorage.setItem("--action-color", actionColor);
    document.querySelector(".action-color").value = "#5a4dff";
  } else {
    const actionColor = document.querySelector(".action-color").value;
    document.documentElement.style.setProperty("--action-color", actionColor);
    localStorage.setItem("--action-color", actionColor);
  }
}

function toggleMode() {
  if (rootElement.classList.contains("day")) {
    rootElement.classList.remove("day");
    rootElement.classList.add("night");
    lightMode.classList.remove("hidden");
    darkMode.classList.add("hidden");
    localStorage.setItem("mode", "night");
  } else {
    rootElement.classList.remove("night");
    rootElement.classList.add("day");
    lightMode.classList.add("hidden");
    darkMode.classList.remove("hidden");
    localStorage.setItem("mode", "day");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const mode = localStorage.getItem("mode");
  if (mode === "night") {
    rootElement.classList.remove("day");
    rootElement.classList.add("night");
    lightMode.classList.remove("hidden");
    darkMode.classList.add("hidden");
  } else {
    rootElement.classList.remove("night");
    rootElement.classList.add("day");
    lightMode.classList.add("hidden");
    darkMode.classList.remove("hidden");
  }
});



function filter_options(no) {
  const target_input = document.querySelector(`.input-${no}`);
  const options = document.querySelectorAll(`.select-${no} option`);
  options.forEach((option) => {
    let value = "";
    for (let i of option.classList) {
      value += ` ${i}`;
    }
    if (value.toLowerCase().includes(target_input.value.toLowerCase())) {
      option.style.display = "block";
    } else {
      option.style.display = "none";
    }
  });
}


const provinceSelect = document.querySelector(".province-select");
const districtSelect = document.querySelector(".district-select");
const villageSelect = document.querySelector(".village-select");

const districtOptions = districtSelect.querySelectorAll("option");
const villageOptions = villageSelect.querySelectorAll("option");

// --- Province → District ---
provinceSelect.addEventListener("change", () => {
  const selectedProvince = provinceSelect.options[provinceSelect.selectedIndex].text;

  districtOptions.forEach((districtOption) => {
    if (districtOption.classList.contains(selectedProvince) || districtOption.value === "") {
      districtOption.style.display = "block";
    } else {
      districtOption.style.display = "none";
    }
  });

  // reset district & village
  districtSelect.value = "";
  villageSelect.value = "";
  villageOptions.forEach(v => {
    if (v.value !== "") v.style.display = "none";
  });
});

// --- District → Village ---
districtSelect.addEventListener("change", () => {
  const selectedDistrict = districtSelect.options[districtSelect.selectedIndex].text;

  villageOptions.forEach((villageOption) => {
    if (villageOption.classList.contains(selectedDistrict) || villageOption.value === "") {
      villageOption.style.display = "block";
    } else {
      villageOption.style.display = "none";
    }
  });

  // reset village
  villageSelect.value = "";
});



function settingsFilter(box) {
  const boxes = document.querySelectorAll(`.${box}`);
  const input = document.querySelector(`.${box}-input`).value.toLowerCase();
  boxes.forEach((box) => {
    if (box.textContent.toLowerCase().includes(input)) {
      box.style.display = "block";
    } else {
      box.style.display = "none";
    }
  });
}


const radioOptions = document.querySelectorAll('.radio-option')
radioOptions.forEach(option => {
    option.addEventListener('click', () => {
      const volumeInput = document.querySelector(".group-Volume") || document.querySelector(".group-جلد") || document.querySelector(".group-جلد") || document.querySelector(".group-المجلد") 
      const pageInput = document.querySelector(".group-Page")|| document.querySelector(".group-پاڼه") || document.querySelector(".group-صفحه") || document.querySelector(".group-الصفحة")
      if (option.childNodes[3].value === "electronic") {
            volumeInput.classList.add("hidden")
            pageInput.classList.add("hidden")
            
          } else {
            volumeInput.classList.remove("hidden")
            pageInput.classList.remove("hidden")
          
        }
    })
})




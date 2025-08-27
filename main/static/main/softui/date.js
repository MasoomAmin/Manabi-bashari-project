const persianMonths = [
  "حمل",
  "ثور",
  "جوزا",
  "سرطان",
  "اسد",
  "سنبله",
  "میزان",
  "عقرب",
  "قوس",
  "جدی",
  "دلو",
  "حوت",
];

const monthLengths = [
  31,
  31,
  31,
  31,
  31,
  31, // Farvardin to Shahrivar
  30,
  30,
  30,
  30,
  30,
  29, // Mehr to Esfand (non-leap year)
];

let selectedYear = null;
let selectedMonth = null;

function showYears(no) {
  const input = document.getElementById(`persianDateInput-${no}`);
  const picker = document.getElementById(`persianDatePicker-${no}`);

  picker.innerHTML = "<div class='grid'></div>";
  const grid = picker.querySelector(".grid");
  for (let y = 1300; y <= 1450; y++) {
    const div = document.createElement("div");
    div.className = "date-item";
    div.textContent = y;
    div.onclick = () => {
      selectedYear = y;
      showMonths(no);
    };
    grid.appendChild(div);
  }
}

function showMonths(no) {
  const input = document.getElementById(`persianDateInput-${no}`);
  const picker = document.getElementById(`persianDatePicker-${no}`);
  picker.innerHTML = `
      <div class='datepicker-header' onclick="showYears()">سال: ${selectedYear}</div>
      <div class='grid'></div>
    `;
  const grid = picker.querySelector(".grid");
  persianMonths.forEach((monthName, index) => {
    const div = document.createElement("div");
    div.className = "date-item";
    div.textContent = monthName;
    div.onclick = () => {
      selectedMonth = index + 1;
      showDays(index, no);
    };
    grid.appendChild(div);
  });
}

function showDays(monthIndex, no) {
  const input = document.getElementById(`persianDateInput-${no}`);
  const picker = document.getElementById(`persianDatePicker-${no}`);

  const days = monthLengths[monthIndex];
  picker.innerHTML = `
      <div class='datepicker-header' onclick="showMonths()"> ${selectedYear} / ${persianMonths[monthIndex]} </div>
      <div class='grid'></div>
    `;
  const grid = picker.querySelector(".grid");
  for (let d = 1; d <= days; d++) {
    const div = document.createElement("div");
    div.className = "date-item";
    div.textContent = d;
    div.onclick = () => {
      const formatted = `${selectedYear}-${String(selectedMonth).padStart(
        2,
        "0"
      )}-${String(d).padStart(2, "0")}`;
      input.value = formatted;
      picker.innerHTML = ""; // hide calendar
    };
    grid.appendChild(div);
  }
}

function renderDateField(no) {
  showYears(no);
}

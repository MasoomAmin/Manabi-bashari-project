const checkBoxForm = document.querySelector(".check-box-form")
const overlay = document.querySelector(".overlay")
const exportButton = document.querySelector("#export-excel")
const closeBtn = document.querySelector('.model-form .close-btn')

exportButton.addEventListener("click",() => {
  checkBoxForm.classList.toggle("open");
  overlay.classList.toggle("activate");
})

closeBtn.addEventListener('click', ()=> {
    checkBoxForm.classList.toggle("open");
  overlay.classList.toggle("activate");
})

overlay.addEventListener("click",() => {
  checkBoxForm.classList.toggle("open");
  overlay.classList.toggle("activate");
})

let counter = 1;

function removeElement(element) {
  element.parentNode.remove();
  counter -= 1;
}

function addInput() {
  const options = document.querySelector(".item").innerHTML;
  const itemsSelect = `
    <div for="" class="select-box">
        <select name="item-${counter}" class="item"  placeholder="Select an item">
            ${options}
        </select>
        <input type="text" name="quantity-${counter}" min="0" placeholder="value" list="family-items" required>
        <button class="close-btn remove-btn" type="button" onclick="removeElement(this)">-</button>
    </div>
    `;
  const itemsForm = document.querySelector(".items-form");
  itemsForm.insertAdjacentHTML("beforeend", itemsSelect);
  counter++;
}
const degrees = document.querySelectorAll(".amount")
const total = document.querySelector(".total").textContent;


degrees.forEach((degree,index) => {
  const chart = document.querySelector(`.amount-${index + 1}`).textContent;
  createDognotChart(`pieChart-${index + 1}`,(Number(chart) * 100) / Number(total));
})




function createDognotChart(elem, percentage) {
  const actionColor = localStorage.getItem("--action-color")
  var ctx = document.getElementById(`${elem}`);
  var chart = new Chart(ctx, {
    type: "doughnut",
    data: {
      datasets: [
        {
          data: [percentage, 100 - percentage],
          backgroundColor: [`${actionColor}`, "rgba(255, 255, 255, 1)"],
          borderColor: [`${actionColor}`, `${actionColor}`],
          borderWidth: 0.2,
        },
      ],
    },
    options: {
      cutoutPercentage: 90,
      legend: {
        display: false,
      },
    },
  });
}


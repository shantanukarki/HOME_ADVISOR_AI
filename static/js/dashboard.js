// ======================================
// HomeAdvisor AI Dashboard
// ======================================

let priceChart = null;
let confidenceChart = null;


// ======================================
// Price Trend
// ======================================


// ======================================
// Load Everything
// ======================================


async function loadDashboard(){

    const response = await fetch("/api/dashboard");

    const data = await response.json();

    if (data.history) {
        createPriceChart(data.history);
        createRiskChart(data.history);
        populateTable(data.history);
    }

    document.getElementById("totalPredictions").textContent =
        data.total_predictions;

    document.getElementById("averagePrice").textContent =
        "£" + Number(data.average_price).toLocaleString();

    document.getElementById("averageConfidence").textContent =
        data.average_confidence + "%";


    document.getElementById("highestPrice").textContent =
        "£" + Number(data.highest_price).toLocaleString();
    
    document.getElementById("lowestPrice").textContent =
        "£" + Number(data.lowest_price).toLocaleString();
    
    document.getElementById("accuracyScore").textContent =
        data.average_confidence + "%";

    document.getElementById("aiStatus").textContent =
        "Online";

    document.getElementById("averageInvestment").textContent =
        data.average_investment + "/10";

}

function createPriceChart(history){

    const labels = history.map((_, i) => `#${i + 1}`);

    const prices = history.map(item => item.predicted_price);

    new Chart(document.getElementById("priceChart"),{

        type:"line",

        data:{

            labels,

            datasets:[{

                label:"Predicted Price",

                data:prices,

                tension:0.35,

                fill:false

            }]

        },

        options:{

            responsive:true,

            maintainAspectRatio:false

        }

    });

}


function createRiskChart(history){

    let low = 0;

    let medium = 0;

    let high = 0;

    history.forEach(item=>{

        if(item.risk.level==="Low") low++;

        else if(item.risk.level==="Medium") medium++;

        else high++;

    });

    new Chart(document.getElementById("riskChart"),{

        type:"doughnut",

        data:{

            labels:["Low","Medium","High"],

            datasets:[{

                data:[low,medium,high]

            }]

        },

        options:{

            responsive:true,

            maintainAspectRatio:false

        }

    });

}

function populateTable(history){

    const tbody=document.getElementById("predictionTable");

    tbody.innerHTML="";

    history.slice().reverse().forEach(item=>{

        tbody.innerHTML+=`

<tr>

<td>${item.created_at}</td>

<td>£${Number(item.predicted_price).toLocaleString()}</td>

<td>${item.confidence.toFixed(1)}%</td>

<td>${item.investment_score}/10</td>

<td>${item.risk.level}</td>

</tr>

`;

    });

}

window.onload = async () => {

    await loadDashboard();

};
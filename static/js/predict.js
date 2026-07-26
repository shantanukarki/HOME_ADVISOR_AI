// =====================================
// HomeAdvisor AI - Predict.js
// =====================================

// ---------- Elements ----------

const form = document.getElementById("predictionForm");
const button = document.querySelector(".predict-btn");

const livePrice = document.getElementById("livePrice");
const liveInsight = document.getElementById("liveInsight");

const confidenceValue = document.getElementById("confidenceValue");
const lowerPrice = document.getElementById("lowerPrice");
const upperPrice = document.getElementById("upperPrice");

const investmentScore = document.getElementById("investmentScore");
const riskLevel = document.getElementById("riskLevel");
const recommendation = document.getElementById("recommendation");

const featureList = document.getElementById("featureList");
const similarContainer = document.getElementById("similarHouses");
const historyList = document.getElementById("historyList");

const inputs = document.querySelectorAll("#predictionForm input");

let timer;

// =====================================
// Read Form
// =====================================

function getData() {

    return {

        OverallQual: document.querySelector("[name='OverallQual']").value.trim(),

        GrLivArea: document.querySelector("[name='GrLivArea']").value.trim(),

        GarageCars: document.querySelector("[name='GarageCars']").value.trim(),

        GarageArea: document.querySelector("[name='GarageArea']").value.trim(),

        TotalBsmtSF: document.querySelector("[name='TotalBsmtSF']").value.trim(),

        LotArea: document.querySelector("[name='LotArea']").value.trim(),

        YearBuilt: document.querySelector("[name='YearBuilt']").value.trim(),

        FullBath: document.querySelector("[name='FullBath']").value.trim(),

        TotRmsAbvGrd: document.querySelector("[name='TotRmsAbvGrd']").value.trim()

    };

}

// =====================================
// Update Similar Houses
// =====================================

function updateSimilarHouses(result){

    similarContainer.innerHTML = "";

    if(!result.similar_houses || result.similar_houses.length === 0){

        similarContainer.innerHTML = `
            <div class="empty-card">
                No similar houses found.
            </div>
        `;

        return;

    }

    result.similar_houses.forEach((house,index)=>{

        similarContainer.innerHTML += `

        <div class="similar-card">

            <div class="similar-top">

                <span class="badge">

                    🏠 House ${index+1}

                </span>

                <span class="similarity">

                    ${house.similarity}%

                </span>

            </div>

            <div class="similar-price">

                $${Number(house.price).toLocaleString()}

            </div>

            <div class="similar-footer">

                <span>Built</span>

                <strong>${house.year}</strong>

            </div>

        </div>

        `;

    });

}

// =====================================
// Update Top Features
// =====================================

function updateFeatures(result){

    featureList.innerHTML = "";

    if(!result.top_features || result.top_features.length === 0){

        featureList.innerHTML = "<p>No feature importance available.</p>";

        return;

    }

    result.top_features.forEach(feature=>{

        const percent = (feature[1] * 100).toFixed(1);

        featureList.innerHTML += `

        <div class="feature-card">

            <div class="feature-header">

                <span>${feature[0]}</span>

                <strong>${percent}%</strong>

            </div>

            <div class="progress">

                <div
                    class="progress-fill"
                    style="width:${percent}%">
                </div>

            </div>

        </div>

        `;

    });

}

function animateValue(element, start, end, duration){

    let startTime = null;

    function animation(currentTime){

        if(!startTime) startTime = currentTime;

        const progress = Math.min((currentTime - startTime) / duration, 1);

        const value = Math.floor(progress * (end - start) + start);

        element.textContent = "£" + value.toLocaleString();

        if(progress < 1){

            requestAnimationFrame(animation);

        }

    }

    requestAnimationFrame(animation);

}

function animatePercentage(element, end, duration){

    let startTime = null;

    function animation(currentTime){

        if(!startTime) startTime = currentTime;

        const progress = Math.min((currentTime-startTime)/duration,1);

        const value = (progress*end).toFixed(1);

        element.textContent = value + "%";

        if(progress<1){

            requestAnimationFrame(animation);

        }

    }

    requestAnimationFrame(animation);

}

function animateScore(element,end,duration){

    let start=null;

    function frame(time){

        if(!start) start=time;

        const progress=Math.min((time-start)/duration,1);

        const value=(progress*end).toFixed(1);

        element.textContent=value+"/10";

        if(progress<1){

            requestAnimationFrame(frame);

        }

    }

    requestAnimationFrame(frame);

}

// =====================================
// Update Prediction Cards
// =====================================

function updatePrediction(result){

    animateValue(livePrice, 0, Number(result.predicted_price), 1200);

    animatePercentage(confidenceValue, result.confidence, 1200);

    animateConfidenceRing(result.confidence);

    lowerPrice.textContent =
        "$" + Number(result.lower_price).toLocaleString();

    upperPrice.textContent =
        "$" + Number(result.upper_price).toLocaleString();

    animateScore(investmentScore, result.investment_score, 1200);

    riskLevel.textContent =
        result.risk.level;

    recommendation.textContent =
        result.recommendation.action;

}

// =====================================
// AI Insight
// =====================================

function updateInsight(confidence){

    function showInsight(text){

        liveInsight.style.opacity = 0;

        setTimeout(()=>{

            liveInsight.textContent = text;

            liveInsight.style.opacity = 1;

        },250);

    }

    if(confidence >= 95){

        showInsight("Outstanding confidence. Prediction is highly reliable.");

    }

    else if(confidence >= 85){

        showInsight("Strong confidence. Reliable prediction.");

    }

    else if(confidence >= 70){

        showInsight("Excellent confidence.");

    }

    else{

        showInsight("Low confidence. More information may help.");

    }

}

// =====================================
// Predict
// =====================================

async function predictLive() {

    // Read form data
    const data = getData();

    // Validate
    if (Object.values(data).some(value => value === "")) {

        liveInsight.textContent = "Please fill all fields.";

        return false;

    }

    // Convert all values to numbers
    Object.keys(data).forEach(key => {

        data[key] = Number(data[key]);

    });

    try {

        const response = await fetch("/api/predict", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        // Backend error
        if (result.error) {

            liveInsight.textContent = result.error;

            return false;

        }

        // Store prediction for AI Chat
        window.currentPrediction = result;

        // Update prediction cards
        updatePrediction(result);

        // Update top features
        updateFeatures(result);

        // Update similar houses
        updateSimilarHouses(result);

        // Update AI insight
        updateInsight(result.confidence);

        // Refresh prediction history
        await loadHistory();

        return true;

    }

    catch (err) {

        console.error(err);

        liveInsight.textContent = "Unable to connect to AI.";

        return false;

    }

}

// ===================================== 
// History
// =====================================

async function loadHistory(){

    try{

        const response = await fetch("/api/history");

        const data = await response.json();

        historyList.innerHTML = "";

        if(data.length === 0){

            historyList.innerHTML = `

                <div class="history-empty">

                    No previous predictions yet.

                </div>

            `;

            return;

        }

        data.slice(0,5).forEach((item,index)=>{

            historyList.innerHTML += `

            <div class="history-card">

                <div class="history-header">

                    <span class="history-number">

                        Prediction #${index+1}

                    </span>

                    <span class="history-confidence">

                        ${Number(item.confidence).toFixed(1)}%

                    </span>

                </div>

                <div class="history-price">

                    $${Number(item.predicted_price).toLocaleString()}

                </div>

            </div>

            `;

        });

    }

    catch(err){

        console.log(err);

        historyList.innerHTML = `

            <div class="history-empty">

                Unable to load history.

            </div>

        `;

    }

}

// =====================================
// Live Typing Prediction
// =====================================

/*inputs.forEach(input=>{

    input.addEventListener("input",()=>{

        clearTimeout(timer);

        timer=setTimeout(predictLive,500);

    });

});*/

// =====================================
// Prevent Form Submit
// =====================================

form.addEventListener("submit", async function(e){

    e.preventDefault();

    button.disabled = true;
    button.innerHTML = "Predicting...";

    // Show AI loader
    const loading = showPredictionLoader();

    try{

        await predictLive();

    }

    catch(err){

        console.error(err);

    }

    finally{

        // Hide AI loader
        hidePredictionLoader(loading);

        button.disabled = false;
        button.innerHTML = "Predict Property";

    }

});

// =====================================
// Startup
// =====================================

window.onload=function(){

    loadHistory();

    liveInsight.textContent =
    "Start entering property details.";

};

function showPredictionLoader(){

    const loader=document.getElementById("predictionLoader");
    const status=document.getElementById("loaderStatus");

    loader.classList.remove("hidden");

    const messages=[

        "Preparing data...",

        "Analysing property features...",

        "Running AI prediction...",

        "Calculating confidence...",

        "Generating recommendations..."

    ];

    let i=0;

    status.textContent=messages[0];

    const interval=setInterval(()=>{

        i++;

        if(i<messages.length){

            status.textContent=messages[i];

        }else{

            clearInterval(interval);

        }

    },600);

    return interval;

}

function hidePredictionLoader(interval){

    clearInterval(interval);

    document
        .getElementById("predictionLoader")
        .classList.add("hidden");

}

function animateConfidenceRing(confidence){

    const circle = document.getElementById("confidenceCircle");

    const radius = 50;

    const circumference = 2 * Math.PI * radius;

    const offset =
        circumference -
        (confidence / 100) * circumference;

    circle.style.strokeDashoffset = offset;

}
/* ===========================
COUNTER
=========================== */

document.querySelectorAll(".counter").forEach(counter=>{

    const update=()=>{

        const target=+counter.dataset.target;

        const current=+counter.innerText;

        const increment=Math.ceil(target/100);

        if(current<target){

            counter.innerText=current+increment;

            setTimeout(update,15);

        }

        else{

            counter.innerText=target;

        }

    }

    update();

});

/* ===========================
CHART
=========================== */

const ctx=document.getElementById("priceChart");

if(ctx){

new Chart(ctx,{

type:"line",

data:{

labels:["Jan","Feb","Mar","Apr","May","Jun"],

datasets:[{

label:"Average Price",

data:[52,58,61,65,72,82],

borderColor:"#00E5FF",

backgroundColor:"rgba(0,229,255,.15)",

fill:true,

tension:.45

}]

},

options:{

responsive:true,

plugins:{

legend:{

labels:{

color:"#fff"

}

}

},

scales:{

x:{

ticks:{

color:"#fff"

},

grid:{

color:"rgba(255,255,255,.08)"

}

},

y:{

ticks:{

color:"#fff"

},

grid:{

color:"rgba(255,255,255,.08)"

}

}

}

}

});

}
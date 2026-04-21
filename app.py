from flask import Flask, render_template, request
from algorithms import quick_sort, merge_sort
from model import predict_crop
from database import init_db, save_record
import json, random, time

app = Flask(__name__)
init_db()

states = [
"Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh",
"Goa","Gujarat","Haryana","Himachal Pradesh","Jharkhand",
"Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur",
"Meghalaya","Mizoram","Nagaland","Odisha","Punjab","Rajasthan",
"Sikkim","Tamil Nadu","Telangana","Tripura","Uttar Pradesh",
"Uttarakhand","West Bengal"
]

def suggest_crop(state):
    if state in ["Punjab","Haryana","Uttar Pradesh"]:
        return "Wheat"
    elif state in ["Rajasthan","Gujarat"]:
        return "Bajra"
    elif state in ["Kerala","West Bengal"]:
        return "Rice"
    return "Mixed"

@app.route("/", methods=["GET","POST"])
def home():

    crop = None
    ai_crop = None
    sorted_profit = []
    temp = random.randint(25,40)
    humidity = random.randint(40,80)

    if request.method == "POST":
        state = request.form["state"]
        soil = request.form["soil"]

        crop = suggest_crop(state)
        ai_crop = predict_crop(temp, humidity, soil)

        profits = [3000,7000,5000,2000]
        sorted_profit = quick_sort(profits)

        save_record(state, ai_crop, max(profits))

    # GRAPH
    sizes = [100,500,1000]
    q_times = []
    m_times = []

    for n in sizes:
        arr = [random.randint(1,10000) for _ in range(n)]

        start = time.time()
        quick_sort(arr)
        q_times.append(time.time()-start)

        start = time.time()
        merge_sort(arr)
        m_times.append(time.time()-start)

    return render_template("index.html",
        states=states,
        crop=crop,
        ai_crop=ai_crop,
        sorted_profit=sorted_profit,
        sizes=json.dumps(sizes),
        q=json.dumps(q_times),
        m=json.dumps(m_times),
        temp=temp,
        humidity=humidity
    )

if __name__ == "__main__":
    app.run(debug=True)
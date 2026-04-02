from flask import Flask,request,jsonify

from logic import prepare_plants, sort_plants, allocate_power

app = Flask(__name__)

#Endpoint /productionplan , only accepts POST
@app.route('/productionplan',methods=['POST'])

def productionplan():
    data = request.get_json()

    load = data['load'] # energy that we need
    fuel = data['fuels'] # fuels price and % wind
    powerplants = data['powerplants'] #powerplants available

    #call for functions on logic.py
    plants = prepare_plants(powerplants,fuel)
    plants = sort_plants(plants)
    result= allocate_power(plants,load)

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True,port=8000)


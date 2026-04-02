#Here you will find de logic behind the problem
#To know which you can use and how much the produce

def calculate_cost(plant, fuels):
    if plant["type"] == "windturbine":
        return 0

    elif plant["type"] == "gasfired":
        return fuels["gas(euro/MWh)"] / plant["efficiency"]

    elif plant["type"] == "turbojet":
        return fuels["kerosine(euro/MWh)"] / plant["efficiency"]


def adjust_wind(plant, fuels):
    if plant["type"] == "windturbine":
        plant["pmax"] = plant["pmax"] * fuels["wind(%)"] / 100


def prepare_plants(powerplants, fuels):
    for plant in powerplants:
        adjust_wind(plant, fuels)
        plant["cost"] = calculate_cost(plant, fuels)

    return powerplants


def sort_plants(plants):
    return sorted(plants, key=lambda x: x["cost"])


def allocate_power(plants, load):
    remaining_load = load
    result = []

    for plant in plants:
        if remaining_load <= 0:
            production = 0
        else:
            production = min(plant["pmax"], remaining_load)

            if production < plant["pmin"]:
                production = 0

        remaining_load -= production

        result.append({
            "name": plant["name"],
            "p": round(production, 1)
        })

    return result


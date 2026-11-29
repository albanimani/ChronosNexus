
from algorithms.route_planning import (
    a_star_search,
    calculate_route_cost
)


def calculate_mission_route(galaxy, mission):
    weights = {
        "distance": 1,
        "fuel": 1,
        "time": 1,
        "risk": 1
    }

    result = a_star_search(
        galaxy,
        mission.origin,
        mission.destination,
        weights,
        mission.cargo_amount
    )

    if result is None:
        return None

    path, total_cost = result

    total_fuel = 0
    total_time = 0

    for i in range(len(path) - 1):
        available_routes = [
            route
            for route in galaxy.get_routes_from(path[i])
            if route.destination == path[i + 1]
            and route.is_available
            and route.capacity >= mission.cargo_amount
        ]

        if not available_routes:
            return None

        route = min(
            available_routes,
            key=lambda route: calculate_route_cost(route, weights)
        )

        total_fuel += route.fuel_consumption
        total_time += route.calculate_expected_travel_time()

    return {
        "path": path,
        "total_cost": total_cost,
        "total_fuel": total_fuel,
        "total_time": total_time
    }


def is_spacecraft_suitable(spacecraft, mission, route_info, departure_time):
    if spacecraft.current_location != mission.origin:
        return False

    if not spacecraft.has_enough_capacity(mission.cargo_amount):
        return False

    if not spacecraft.has_enough_fuel(route_info["total_fuel"]):
        return False

    if not spacecraft.has_capability(mission.required_capabilities):
        return False

    if not spacecraft.is_available(departure_time):
        return False

    arrival_time = departure_time + route_info["total_time"]

    if arrival_time > mission.deadline:
        return False

    return True


def schedule_mission(galaxy, mission, departure_time, failure_counts=None):
    candidate_spacecraft = []

    for spacecraft in galaxy.spacecraft.values():
        if (
            spacecraft.current_location == mission.origin
            and spacecraft.has_enough_capacity(mission.cargo_amount)
            and spacecraft.has_capability(mission.required_capabilities)
            and spacecraft.is_available(departure_time)
        ):
            candidate_spacecraft.append(spacecraft)

    if not candidate_spacecraft:
        if failure_counts is not None:
            failure_counts["no_spacecraft"] += 1
        return None

    route_info = calculate_mission_route(galaxy, mission)

    if route_info is None:
        if failure_counts is not None:
            failure_counts["no_route"] += 1
        return None
    suitable_spacecraft = []

    for spacecraft in candidate_spacecraft:
        if is_spacecraft_suitable(
            spacecraft,
            mission,
            route_info,
            departure_time
        ):
            suitable_spacecraft.append(spacecraft)

    if not suitable_spacecraft:
        if failure_counts is not None:
            failure_counts["not_suitable"] += 1

            has_enough_fuel = any(
                spacecraft.has_enough_fuel(route_info["total_fuel"])
                for spacecraft in candidate_spacecraft
            )

            if not has_enough_fuel:
                failure_counts["not_enough_fuel"] += 1
            else:
                failure_counts["deadline_exceeded"] += 1

        return None

    

    selected_spacecraft = min(
        suitable_spacecraft,
        key=lambda spacecraft: spacecraft.operating_cost
    )

    mission.assign_spacecraft(
        selected_spacecraft,
        departure_time
    )

    selected_spacecraft.current_location = mission.destination
    selected_spacecraft.current_fuel -= route_info["total_fuel"]
    selected_spacecraft.available_at = (
        departure_time + route_info["total_time"]
    )

    return {
        "mission": mission.name,
        "spacecraft": selected_spacecraft.name,
        "route": route_info["path"],
        "departure_time": departure_time,
        "arrival_time": departure_time + route_info["total_time"],
        "total_fuel": route_info["total_fuel"],
        "total_cost": route_info["total_cost"]
    }


def schedule_missions(galaxy, missions, departure_time, show_failures=True):
    sorted_missions = sorted(
        missions,
        key=lambda mission: (-mission.priority, mission.deadline)
    )

    scheduled_missions = []
    failure_counts = {
        "no_route": 0,
        "no_spacecraft": 0,
        "not_suitable": 0,
        "not_enough_fuel": 0,
        "deadline_exceeded": 0
    }

    for mission in sorted_missions:
        result = schedule_mission(
            galaxy,
            mission,
            departure_time,
            failure_counts
        )

        if result is not None:
            scheduled_missions.append(result)


    if show_failures:
        print("\nMission scheduling failures:")
        print(f"No spacecraft: {failure_counts['no_spacecraft']}")
        print(f"No route: {failure_counts['no_route']}")
        print(f"Not suitable: {failure_counts['not_suitable']}")
        print(f"Not enough fuel: {failure_counts['not_enough_fuel']}")
        print(f"Deadline exceeded: {failure_counts['deadline_exceeded']}")

    return scheduled_missions
def individual_serial(sprint) -> dict:
    return {
        "id": str(sprint["_id"]),
        "name": sprint["name"],
        "description": sprint["description"]
    }

def list_serial(sprints) -> list:
    return [individual_serial(sprint) for sprint in sprints]
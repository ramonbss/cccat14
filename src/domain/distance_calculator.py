from math import asin, cos, radians, sin, sqrt

from src.domain.Position import Position


class DistanceCalculator:
    @staticmethod
    def calculate_total_distance(positions: list[Position]):
        total_distance = 0.0

        print(f"\nPositions: {positions}\n")

        for i in range(1, len(positions)):
            lat1, lon1 = positions[i - 1].lat, positions[i - 1].long
            lat2, lon2 = positions[i].lat, positions[i].long
            total_distance += DistanceCalculator.calculate(lat1, lon1, lat2, lon2)

        return round(total_distance)

    @staticmethod
    def calculate(lat1, lon1, lat2, lon2):
        # Convert latitude and longitude from degrees to radians
        lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

        # Haversine formula
        dlon = lon2 - lon1
        dlat = lat2 - lat1
        a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
        c = 2 * asin(sqrt(a))
        r = 6371  # Radius of Earth in kilometers
        return c * r

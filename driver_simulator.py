import requests
import time

URL = "http://172.17.213.192:8000/update_location"

# Route coordinates for shuttles
routes = {
   1:[(12.9740913, 79.1636603),(12.972326, 79.166234),(12.9683890, 79.1559597)], #qblocktoprptomaingate
   2:[(12.972326, 79.166234),(12.971113, 79.159263),(12.968662, 79.159314)], #prptotttolhh
   3: [(12.9683890, 79.1559597),(12.9740913, 79.1636603)], #maingatetoqblock 
   4: [(12.968662, 79.159314),(12.971113, 79.159263),(12.972326, 79.166234)], #lhhtotttoprp 
   5:[(12.972326, 79.166234),(12.9740913, 79.1636603)], #prptoqblock
   6: [(12.968662, 79.159314),(12.9683890, 79.1559597)] #lhhtomaingate    
}

# Track shuttle position in route
positions = {sid: 0 for sid in routes}

while True:
    for shuttle_id in routes:

        shuttle_type = "mens" if shuttle_id % 2 != 0 else "ladies"

        route = routes[shuttle_id]
        pos = positions[shuttle_id]

        lat, lon = route[pos]

        data = {
            "shuttle_id": shuttle_id,
            "shuttle_type": shuttle_type,
            "latitude": lat,
            "longitude": lon
        }

        try:
            requests.post(URL, json=data)
            print(f"Shuttle {shuttle_id} ({shuttle_type}) sent:", data)
        except Exception as e:
            print("Error sending data:", e)

        # Move shuttle forward in route
        positions[shuttle_id] = (pos + 1) % len(route)

    time.sleep(4)



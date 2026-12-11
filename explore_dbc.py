import cantools

db = cantools.database.load_file("dbc/vehicle.dbc")

print("Messages in our DBC:")
for msg in db.messages:
    print(f"  0x{msg.frame_id:03X} {msg.name:<13} sender={msg.senders[0]:<10} "
          f"every {msg.cycle_time} ms, signals={[s.name for s in msg.signals]}")

speed_msg = db.get_message_by_name("VehicleSpeed")
raw = speed_msg.encode({"Speed": 100.0, "Gear": 3, "Counter": 0, "Checksum": 0})
print("\nEncoded 100 km/h in gear D ->", raw.hex(" "))

decoded = speed_msg.decode(raw)
print("Decoded back ->", decoded)

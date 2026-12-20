import pygame
import serial
import serial.tools.list_ports



def choose_arduino_port():
  ports = list(serial.tools.list_ports.comports())

  if not ports:
    print("No ports found.")
    return None

  if len(ports) == 1:
    print(f"Automatically chosen one available port: {ports[0].device}")
    return ports[0].device

  print("Available serial ports:")
  for i, port in enumerate(ports, start=1):
    desc = port.description or "Unknown description"
    print(f"  {i}. {port.device} — {desc}")

  while True:
    choice = (
        input(f"Choose port (1-{len(ports)}) or press Enter for number 1: ")
        .strip()
    )
    if choice == "":
      return ports[0].device
    if choice.isdigit():
      idx = int(choice) - 1
      if 0 <= idx < len(ports):
        return ports[idx].device
    print("Invalid entry, choose again.")

port_name = choose_arduino_port()
ser = (serial.Serial(port_name, baudrate=9600, timeout=0.05) if port_name else None)

window_width = 1000
window_height = 1000

x_coordinate = window_width/2
y_coordinate = window_height/2
button_state = 1

pygame.font.init()
window = pygame.display.set_mode((window_width, window_height))
exit = False

while not exit:
    window.fill((0,0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True

    if ser and ser.in_waiting > 0:
        raw_line = ser.readline()
        clean_line = raw_line.decode("utf-8", errors="ignore").strip()
        parts = clean_line.split(",")

        if len(parts) == 3:
            try:
                raw_x_coordinate = int(parts[0])
                raw_y_coordinate = int(parts[1])
                button_state = int(parts[2])

                x_coordinate = int((raw_x_coordinate / 1023) * window_width)
                y_coordinate = int((raw_y_coordinate / 1023) * window_height)
            except ValueError:
                pass

    if button_state == 0:                
      pygame.draw.circle(surface=window,color = (0,0,255), center= (x_coordinate,y_coordinate), radius= 25)
    else:
      pygame.draw.circle(surface=window,color = (0,255,0), center= (x_coordinate,y_coordinate), radius= 25)

    pygame.display.update()
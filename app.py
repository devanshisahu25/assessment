# Temperature Converter Application
# Author: devanshi

import os
from http.server import HTTPServer, BaseHTTPRequestHandler

def c_to_f(celsius):
    return round((celsius * 9 / 5) + 32, 2)

def f_to_c(fahrenheit):
    return round((fahrenheit - 32) * 5 / 9, 2)

def c_to_k(celsius):
    return round(celsius + 273.15, 2)

class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        user = os.getenv("APP_USER", "devanshi")
        env = os.getenv("APP_ENV", "docker-standalone")
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        output = (
            f"Welcome, {user}! Temperature Converter App ({env})\n"
            f"25 C to Fahrenheit: {c_to_f(25)}\n"
            f"77 F to Celsius: {f_to_c(77)}\n"
            f"25 C to Kelvin: {c_to_k(25)}\n"
        )
        self.wfile.write(output.encode())

if __name__ == "__main__":
    user = os.getenv("APP_USER", "devanshi")
    print(f"Welcome, {user}! Temperature Converter App", flush=True)
    print("25 C to Fahrenheit:", c_to_f(25), flush=True)
    print("77 F to Celsius:", f_to_c(77), flush=True)
    print("25 C to Kelvin:", c_to_k(25), flush=True)
    print("Server running on port 8080...", flush=True)
    HTTPServer(("0.0.0.0", 8080), AppHandler).serve_forever()
